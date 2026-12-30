# Kiểm animation A10, 2026-12-23 21:26:43

Bộ clip: `<tam>/claude/s/762023681366/scratchpad/qa/gop` (bộ `v3 dot1+dot2`), đo trên bản chép. Người kiểm không dựng clip. Chưa kiểm trong UE. Bộ kiểm phiên bản `3e98eb443a`, mốc đo bằng phiên bản khác nên số chỉ so được gần đúng.

## Nhận định của người kiểm (đợt 2)

| Clip | Kết luận | Lý do chính |
|---|---|---|
| AS_SlashHeavy | **Phải sửa** | Khung 58 đến 65 cả hai chân cách sàn, cao nhất 3,8 cm ở khung 63 |
| AS_Jump | **Phải sửa** | Cả hai chân cách sàn khi đang lấy đà (khung 6 đến 8, tới 2,2 cm) và khi đứng dậy (khung 44 đến 47, tới 2,4 cm) |
| AS_SlashMove | Đạt có cảnh báo | Chỉ khi phát tách lớp; nên đặt Blend Depth 3 để eo không vặn ở một khớp |
| AS_IdlePlant | Đạt | Không có lỗi, không có cảnh báo |
| AS_IdleToPlant, AS_PlantToIdle | Đạt có cảnh báo | Cẳng tay phải xoắn 77 độ (khung 10 và khung 20), ngưỡng cảnh báo 75 |
| IdlePlant sang Slash, blend 0,15 s | Đạt có cảnh báo | Tay lún 15,9 mm nhưng không nhìn ra ở cự ly camera |

### Việc phải sửa
1. **AS_SlashHeavy, khung 58 đến 65.** Hai chân cùng nhấc từ khung 58; chân phải đặt xuống ở khung 66, chân trái ở khung 68. Nguồn chỉ hở khoảng 1,5 đến 3 cm trong 4 khung (59 đến 62), clip kéo thành 8 khung và 3,8 cm. Cần giữ foot_r chạm sàn tới khi foot_l đặt xong rồi mới bước. Ảnh `rieng_heavy_chan.png`.
2. **AS_Jump, khung 6 đến 8 và 44 đến 47.** Nguồn giữ hai chân trên sàn ở cả hai đoạn; lỗi do hai bước đổi thế chân thêm vào bị chồng thời gian. Cần cho foot_l đặt xuống xong (khung 9) rồi foot_r mới nhấc, và ở cuối thì chân phải chờ chân trái (đang đặt xuống ở khung 48). Ảnh `rieng_jump_chan.png`.

Hai lỗi này trước đây bộ kiểm bỏ sót vì clip có pha bay được miễn phép đo lơ lửng. Nay chỉ miễn trong đoạn rời đất đến chạm đất đã khai.

### SlashMove tách lớp từ spine_01 (tự mô phỏng, 8 pha Walk 180 và 8 pha Run 320)
| | Walk 180 | Run 320 |
|---|---|---|
| Trượt chân, lõi pha chạm / mép pha | 0,03 / 0,11 cm/khung | 0,06 / 0,09 cm/khung |
| Kiếm cắt thân, váy, khăn, tóc, tay | 0 | 0 |
| Mũi kiếm thấp nhất | 16,4 cm | 11,9 cm |
| Góc vặn tại spine_01, Blend Depth mặc định | 46 đến 60 độ | 50 đến 58 độ |
| Góc vặn lớn nhất ở một đốt, Blend Depth 3 | 27 độ | 29 độ |

- Người làm khai trượt 0,6 và 1,0 cm/khung. Số của tôi thấp hơn vì định nghĩa khác (trung vị các đỉnh đế đang chạm sàn); chân không bị lớp trên tác động nên kết luận giống nhau.
- Dáng thân trên hợp lý, nhưng hông đi thẳng trong khi ngực xoay lấy đà nên toàn bộ góc dồn vào một khớp ở khung 8 đến 9: nguồn chỉ 27 độ. Ảnh `rieng_eo.png` cho thấy hở giữa áo giáp và cạp váy ở lưng.
- Đặt **Blend Depth = 3** (trọng số spine_01 1/3, spine_02 2/3, chest 1): khe hở nhỏ lại, vẫn 0 va chạm, mũi kiếm thấp nhất 11,6 cm, đường mũi kiếm chỉ đổi tối đa 6 cm. Không cần sửa clip. Tổng góc ngực so với hông vẫn 54 đến 68 độ (nguồn 35).

### SlashHeavy
- Đường bay: khớp parabol khung 21 đến 36, gia tốc hông 987 cm/s² và trọng tâm ước lượng 1029 cm/s² (rơi tự do là 981), lệch tối đa 1,5 và 1,0 cm. Giống rơi tự do. **Đạt.**
- Tiếp đất: chân phải còn 0,3 cm ở khung 37, chân trái 0,5 cm ở khung 38, không lún. **Đạt.**
- Chân trái trượt 0,65 cm/khung ở khung 15 và trôi 2,65 cm (pha chạm kết thúc khung 4): trên ngưỡng cảnh báo (0,5 và 2), dưới ngưỡng lỗi (1 và 4). Nên sửa cùng lượt.
- Bắp tay trái khung 14: quay 50 độ/khung quanh cha, nguồn chỉ 5. Hướng cánh tay đổi 20 độ (nguồn 25), nên phần dư là tự xoay quanh trục, dồn trong hai khung 14 và 15. Ảnh `rieng_heavy_tay.png` không thấy khuỷu nhảy hay da gãy. Cảnh báo nhẹ, nên xem lại trên bản 142 xương.
- calf_r nhảy 4,4 cm ở khung 13: chuyển động của nguồn (nguồn 4,3 cm), không phải lỗi.

### Jump
- Lấy đà, bay, tiếp đất đúng thứ tự và đúng khung khai (rời đất 15, chạm đất 33), không lún sàn.
- Đường bay **không** giống rơi tự do: gia tốc khớp 1387 cm/s², lệch 3,5 cm; hông chậm lại ở khung 23 đến 27 rồi rơi nhanh. Nguồn cũng vậy (trọng tâm 1498), nên là chất của clip nguồn. Cảnh báo, tùy ý sửa.
- Đầu nảy 1,15 cm ở khung 32: nguồn 1,01 cm ở cùng khung. Đó là cú chạm đất, không phải lỗi; bộ kiểm nay không còn báo.
- Tay phải lệch nguồn 46 độ và chân vươn 2,41 lần: đồng ý với người làm là cố ý (giữ kiếm, về thế AS_Idle).

### Đang chống kiếm bấm chém, blend 0,15 s (4 pha của IdlePlant)
- Tay lún nhất 15,9 mm ở khung 4, vượt 10 mm chưa tới một khung (khoảng 0,03 s), giống nhau ở cả 4 pha. Lúc đó ngón còn mở và kiếm đang đi nhanh; nhìn từ sau (`rieng_chong_xa.png`) không thấy, chỉ thấy khi cận (`rieng_chong_gan.png`).
- Mũi kiếm chìm sàn tối đa 0,4 cm, chân quệt sàn 1,2 cm trong một khung khi bước. Chấp nhận được.
- Đổi blend không giảm lún (0,08 đến 0,2 s đều 15,9 đến 17,6 mm); 0,08 và 0,1 làm mũi giật mạnh hơn. Giữ 0,15.

### Số 47 độ và 36 độ của AS_Slash
Không phải do tập clip. Lượt ra 47 độ chạy lúc 20:53:39, trước khi bộ kiểm có phép tự căn thời gian (sửa lúc 20:54:58); lượt 36 độ chạy sau đó. Cùng một phiên bản, chạy tập 2, 6 và 12 clip: mọi phép của các clip chung cho kết quả giống hệt, tay phải đều 36,3 độ. Đã sửa: báo cáo ghi mã phiên bản bộ kiểm; Jump và SlashHeavy cũng được tự căn thời gian dù không khai đoạn nguồn; phép nối và phép vào từ Idle nay gồm cả clip đợt 2.

### Giới hạn
- Chưa thử trong UE; tách lớp và blend là mô phỏng bằng số.
- Đo trên lưới v3 74 xương nên váy chỉ là ước lượng. Vạt váy theo xương chìm dưới sàn khi ngồi thấp: Jump 19 cm (khung 10), SlashMove 19 cm (khung 12), SlashHeavy 17 cm (khung 45). Cần xem lại khi có vải hoặc bản 142 xương.
- SlashMove: chân khóa khác hẳn nguồn nên không căn từng khung được; các số "lệch nguồn" của clip này chỉ là ước lượng, ba phép Lỗi về hướng và biên độ là thay đổi cố ý.
- Lỗi còn hiện ở Run, Slash, WalkToIdle của đợt 1 không đổi so với lượt `qa_v3_sua1`.
- Trọng tâm tính theo bảng tỉ lệ khối lượng cơ thể người, không gồm giáp và kiếm.


## Tổng hợp

| Clip | Khung | Xương | Lưới đo | Lỗi | Cảnh báo | Chưa đo | Kết luận | Ảnh |
|---|---|---|---|---|---|---|---|---|
| AS_Idle | 180 | 74 | v3 tạm | 0 | 2 | 0 | Đạt, có cảnh báo | [AS_Idle_xau_nhat.png](AS_Idle_xau_nhat.png) |
| AS_IdlePlant | 210 | 74 | v3 tạm | 0 | 0 | 1 | Đạt | [AS_IdlePlant_xau_nhat.png](AS_IdlePlant_xau_nhat.png) |
| AS_IdleToPlant | 30 | 74 | v3 tạm | 0 | 1 | 1 | Đạt, có cảnh báo | [AS_IdleToPlant_xau_nhat.png](AS_IdleToPlant_xau_nhat.png) |
| AS_IdleToWalk | 18 | 74 | v3 tạm | 0 | 0 | 1 | Đạt | [AS_IdleToWalk_xau_nhat.png](AS_IdleToWalk_xau_nhat.png) |
| AS_Jump | 52 | 74 | v3 tạm | 3 | 1 | 0 | **Lỗi** | [AS_Jump_xau_nhat.png](AS_Jump_xau_nhat.png) |
| AS_PlantToIdle | 30 | 74 | v3 tạm | 0 | 1 | 1 | Đạt, có cảnh báo | [AS_PlantToIdle_xau_nhat.png](AS_PlantToIdle_xau_nhat.png) |
| AS_Run | 24 | 74 | v3 tạm | 1 | 2 | 0 | **Lỗi** | [AS_Run_xau_nhat.png](AS_Run_xau_nhat.png) |
| AS_Slash | 44 | 74 | v3 tạm | 3 | 2 | 0 | **Lỗi** | [AS_Slash_xau_nhat.png](AS_Slash_xau_nhat.png) |
| AS_SlashHeavy | 71 | 74 | v3 tạm | 1 | 8 | 0 | **Lỗi** | [AS_SlashHeavy_xau_nhat.png](AS_SlashHeavy_xau_nhat.png) |
| AS_SlashMove | 37 | 74 | v3 tạm | 3 | 6 | 0 | **Lỗi** | [AS_SlashMove_xau_nhat.png](AS_SlashMove_xau_nhat.png) |
| AS_Walk | 28 | 74 | v3 tạm | 0 | 3 | 0 | Đạt, có cảnh báo | [AS_Walk_xau_nhat.png](AS_Walk_xau_nhat.png) |
| AS_WalkToIdle | 20 | 74 | v3 tạm | 1 | 2 | 0 | **Lỗi** | [AS_WalkToIdle_xau_nhat.png](AS_WalkToIdle_xau_nhat.png) |

## Lỗi

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_Jump | Lơ lửng ngoài đoạn bay: chân thấp nhất cách sàn | 2.37 cm | <= 1, lỗi khi > 2 | 45 | 7 khung trên 1 cm: 6, 7, 8, 44, 45, 46, 47 |
| AS_Jump | Hướng đoạn tay phải (tay kiếm) | 45.9 độ | <= 15, lỗi khi > 28 | 37 | lowerarm_r; xấu nhất 69 độ |
| AS_Jump | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.41 lần | <= 1.35, lỗi khi > 1.8 |  | chân trái vươn: clip 32.5, nguồn 13.5; hông nhấp nhô 91.5/98.2, hông xoay 52.9/42.1, hông nghiêng 21.8/24.2, ngực xoay 59.3/40.6, chân trái vươn 32.5/13.5, tay trái vung 64.5/43.5, chân phải vươn 44.0/43.4, tay phải vung 24.3/21.4 |
| AS_Run | Hướng đoạn tay phải (tay kiếm) | 36.2 độ | <= 15, lỗi khi > 28 | 21 | lowerarm_r; xấu nhất 79 độ |
| AS_Slash | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 26.6 độ | <= 12, lỗi khi > 20 | 3 | calf_r; xấu nhất 53 độ |
| AS_Slash | Hướng đoạn tay phải (tay kiếm) | 36.3 độ | <= 15, lỗi khi > 28 | 7 | upperarm_r; xấu nhất 84 độ |
| AS_Slash | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.28 lần | <= 1.35, lỗi khi > 1.8 |  | chân phải vươn: clip 35.2, nguồn 80.4; hông nhấp nhô 12.3/14.0, hông xoay 94.9/108.1, hông nghiêng 14.1/15.7, ngực xoay 127.3/137.5, chân trái vươn 31.6/45.0, tay trái vung 80.1/77.0, chân phải vươn 35.2/80.4, tay phải vung 89.0/89.8 |
| AS_SlashHeavy | Lơ lửng ngoài đoạn bay: chân thấp nhất cách sàn | 3.75 cm | <= 1, lỗi khi > 2 | 63 | 7 khung trên 1 cm: 59, 60, 61, 62, 63, 64, 65 |
| AS_SlashMove | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 49.8 độ | <= 12, lỗi khi > 20 | 9 | thigh_r; xấu nhất 67 độ |
| AS_SlashMove | Hướng đoạn tay phải (tay kiếm) | 31.0 độ | <= 15, lỗi khi > 28 | 6 | upperarm_r; xấu nhất 93 độ |
| AS_SlashMove | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 3.91 lần | <= 1.35, lỗi khi > 1.8 |  | chân phải vươn: clip 20.9, nguồn 81.9; hông nhấp nhô 10.9/14.0, hông xoay 56.6/109.2, hông nghiêng 7.7/15.6, ngực xoay 88.1/137.1, chân trái vươn 20.6/44.4, tay trái vung 75.9/76.3, chân phải vươn 20.9/81.9, tay phải vung 87.1/90.1 |
| AS_WalkToIdle | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 3.88 lần | <= 1.35, lỗi khi > 1.8 |  | hông xoay: clip 2.3, nguồn 8.8; hông nhấp nhô 6.3/6.2, hông xoay 2.3/8.8, hông nghiêng 6.6/4.8, ngực xoay 9.7/8.7, chân trái vươn 22.4/36.6, tay trái vung 38.9/14.7, chân phải vươn 36.2/42.8, tay phải vung 9.4/19.1 |

## Cảnh báo

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_Idle | Hướng đoạn tay phải (tay kiếm) | 26.8 độ | <= 15, lỗi khi > 28 | 97 | lowerarm_r; xấu nhất 27 độ |
| AS_Idle | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.57 lần | <= 1.35, lỗi khi > 1.8 |  | ngực xoay: clip 4.6, nguồn 2.9; hông nhấp nhô 0.1/0.1, hông xoay 1.3/1.3, hông nghiêng 0.7/0.7, ngực xoay 4.6/2.9, chân trái vươn 0.8/0.9, tay trái vung 1.6/1.8, chân phải vươn 0.8/0.8, tay phải vung 1.7/1.3 |
| AS_IdleToPlant | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 76.89 độ | <= 75, lỗi khi > 100 | 10 | từ -77 đến 22 độ; nhanh nhất 16 độ/khung |
| AS_Jump | Khung nhảy, ngoài đoạn vung | 1.48 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 16 | calf_l nhảy 3.25 cm; 1 chỗ vượt; so với clip nguồn |
| AS_PlantToIdle | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 76.89 độ | <= 75, lỗi khi > 100 | 20 | từ -77 đến 22 độ; nhanh nhất 16 độ/khung |
| AS_Run | Khung nhảy, ngoài đoạn vung | 1.79 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 23 | hand_l nhảy 0.72 cm; 9 chỗ vượt; so với clip nguồn |
| AS_Run | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.47 lần | <= 1.35, lỗi khi > 1.8 |  | hông nhấp nhô: clip 6.0, nguồn 8.8; hông nhấp nhô 6.0/8.8, hông xoay 9.8/9.9, hông nghiêng 8.1/8.0, ngực xoay 45.1/45.2, chân trái vươn 69.9/69.9, tay trái vung 52.6/52.7, chân phải vươn 61.7/70.1, tay phải vung 27.2/57.9 |
| AS_Slash | Đầu nối AS_Idle, đổi vận tốc đột ngột | 5.67 cm/khung | <= 27.64 (gia tốc lớn nhất trong clip) và <= 3 | 0 | middle_01_r |
| AS_Slash | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 98.84 độ | <= 75, lỗi khi > 100 | 7 | từ -99 đến 69 độ; nhanh nhất 28 độ/khung |
| AS_SlashHeavy | Đầu nối AS_Idle, đổi vận tốc đột ngột | 4.39 cm/khung | <= 93.31 (gia tốc lớn nhất trong clip) và <= 3 | 0 | index_03_l |
| AS_SlashHeavy | Trượt chân trái, cm/khung | 0.65 | <= 0.5, lỗi khi > 1 | 15 | tốc độ bảng theo khung |
| AS_SlashHeavy | Trôi cộng dồn một pha chạm, chân trái | 2.65 cm | <= 2, lỗi khi > 4 | 4 |  |
| AS_SlashHeavy | Trôi cộng dồn một pha chạm, chân phải | 2.29 cm | <= 2, lỗi khi > 4 | 13 |  |
| AS_SlashHeavy | Khung nhảy, ngoài đoạn vung | 1.31 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 60 | calf_l nhảy 2.88 cm; 1 chỗ vượt; so với clip nguồn |
| AS_SlashHeavy | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 50 độ/khung | <= 45 (1350 độ/s) | 14 | upperarm_l |
| AS_SlashHeavy | Hướng đoạn tay phải (tay kiếm) | 19.0 độ | <= 15, lỗi khi > 28 | 0 | lowerarm_r; xấu nhất 36 độ |
| AS_SlashHeavy | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 88.03 độ | <= 75, lỗi khi > 100 | 9 | từ -88 đến 37 độ; nhanh nhất 29 độ/khung |
| AS_SlashMove | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.39 cm/khung | <= 27.56 (gia tốc lớn nhất trong clip) và <= 3 | 0 | ball_r |
| AS_SlashMove | Cuối nối AS_Walk, đổi vận tốc đột ngột | 5.33 cm/khung | <= 27.56 (gia tốc lớn nhất trong clip) và <= 3 | 37 | ball_r |
| AS_SlashMove | Khung nhảy, trong đoạn vung | 1.47 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 12 | hand_r nhảy 7.56 cm; 3 chỗ vượt; so với clip nguồn |
| AS_SlashMove | Hướng đoạn tay trái | 19.5 độ | <= 15, lỗi khi > 28 | 0 | upperarm_l; xấu nhất 79 độ |
| AS_SlashMove | Quay hông, ngực, đầu so với nguồn (trung vị) | 19.1 độ | <= 15, lỗi khi > 25 | 37 | chest, pelvis 16, chest 19, head 13, foot_l 28, foot_r 36 |
| AS_SlashMove | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 98.31 độ | <= 75, lỗi khi > 100 | 7 | từ -98 đến 70 độ; nhanh nhất 24 độ/khung |
| AS_Walk | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 1.28 lần | <= 1.2, lỗi khi > 1.6 | 0 | skirt_fr_02: bước nhảy 1.27 cm/khung, lớn nhất trong clip 0.99 |
| AS_Walk | Khung nhảy, ngoài đoạn vung | 1.51 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 15 | calf_l nhảy 1.19 cm; 7 chỗ vượt; so với clip nguồn |
| AS_Walk | Hướng đoạn tay phải (tay kiếm) | 26.9 độ | <= 15, lỗi khi > 28 | 15 | upperarm_r; xấu nhất 36 độ |
| AS_WalkToIdle | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.98 cm/khung | <= 3.96 (gia tốc lớn nhất trong clip) và <= 3 | 0 | ring_01_l |
| AS_WalkToIdle | Hướng đoạn tay phải (tay kiếm) | 22.4 độ | <= 15, lỗi khi > 28 | 8 | lowerarm_r; xấu nhất 28 độ |

## Chưa đo được

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_IdlePlant | So với clip nguồn | - |  |  | không có clip nguồn tương ứng |
| AS_IdleToPlant | So với clip nguồn | - |  |  | không có clip nguồn tương ứng |
| AS_IdleToWalk | So với clip nguồn | - |  |  | không có clip nguồn tương ứng |
| AS_PlantToIdle | So với clip nguồn | - |  |  | không có clip nguồn tương ứng |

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
| truot_chan | AS_Walk | quay đùi trái 6° trong pha trụ | Đúng | Trượt chân trái, cm/khung = 1.27 (trước: 0.11); Trôi cộng dồn một pha chạm, chân trái = 4.16 cm (trước: 0.38 cm) | Đế giày lún sàn, Toàn thân dưới sàn (trừ vải) |
| kiem_qua_than | AS_SlashMove | bẻ cổ tay cho lưỡi quét qua bụng | Đúng | Kiếm cắt thân và giáp = 35/174 mẫu, 718 cặp mặt (trước: 0) | Khung nhảy, trong đoạn vung, Khung mũi nhanh nhất so với notify, Kiếm cắt cẳng tay phải |
| giat_mot_khung | AS_Idle | quay vai trái 6° đúng một khung | Đúng | Khung nhảy, ngoài đoạn vung = 14.30 lần mức tự nhiên (trước: 0.21 lần mức tự nhiên) | Biên độ nhịp thân và chân, tỉ lệ tệ nhất |
| vong_lap_gay | AS_Walk | kéo thời gian: tư thế đầu cuối vẫn trùng, vận tốc thì không | Đúng | Vận tốc liên tục qua mối nối, vị trí = 2.24 lần (trước: 1.20 lần) | Trượt chân trái, cm/khung, Trôi cộng dồn một pha chạm, chân trái, Trượt chân phải, cm/khung, Trôi cộng dồn một pha chạm, chân phải |
| goi_gap_nguoc | AS_Run | gối trái gập ngược 15° | Đúng | Gối trái gập ngược = 14.86 độ (trước: 0.00 độ) | Trượt chân trái, cm/khung, Trôi cộng dồn một pha chạm, chân trái, Đế giày lún sàn, Toàn thân dưới sàn (trừ vải) |
| luoi_nam_ngang | AS_Slash | xoay kiếm 80° quanh trục của nó | Đúng | Cạnh chém đi trước, tại khung nhanh nhất = 79.96 độ (trước: 0.04 độ); Cạnh chém đi trước, trung vị cửa sổ vung = 79.96 độ (trước: 0.68 độ) |  |
| lun_4cm | AS_Walk | hạ cả người 4 cm | Đúng | Đế giày lún sàn = 4.00 cm (trước: 0.00 cm) | Trượt chân trái, cm/khung, Trôi cộng dồn một pha chạm, chân trái, Toàn thân dưới sàn (trừ vải) |
| lo_lung_4cm | AS_Walk | nâng cả người 4 cm | Đúng | Lơ lửng: chân thấp nhất cách sàn = 4.65 cm (trước: 0.65 cm) |  |
| scale_105 | AS_Run | ngực phóng 1,05 đúng một khung | Đúng | Scale xương = lệch 0.0500 (trước: lệch 0.0000) |  |
| root_troi | AS_Walk | root trôi 20 cm | Đúng | Root đứng yên = 20.000 cm, 0.000 độ (trước: 0.000 cm, 0.000 độ) | Tư thế khung đầu = cuối, Trôi cộng dồn một pha chạm, chân trái, Trôi cộng dồn một pha chạm, chân phải, Tốc độ thật của chân trụ so với khai báo |
| nguon_so_voi_chinh_no | nguồn Walking | lấy mẫu lại 30 fps, không sửa | Đúng | Hướng đoạn chân (trung vị, đoạn tệ nhất) = 0.0 độ; Hướng đoạn tay trái = 0.0 độ |  |
| mat_tinh_cach | nguồn Walking | giữ nguyên chân, đông cứng cột sống và tay trái | Đúng | Biên độ nhịp thân và chân, tỉ lệ tệ nhất = 7.72 lần |  |
| quen_play_rate | AS_Walk | phát ở play rate 1 trong khi nhân vật đi 180 cm/s | Đúng | đo 0.64 cm/khung, tính tay 0.61; đúng play rate thì 0.05 |  |
| quen_play_rate | AS_Run | phát ở play rate 1 trong khi nhân vật đi 320 cm/s | Đúng | đo 2.26 cm/khung, tính tay 2.18; đúng play rate thì 0.14 |  |
| xoan_60_do | AS_Idle | vặn bắp tay trái 60° quanh trục xương | Đúng | đo thêm 60.0 độ |  |
| lo_lung_ngoai_doan_bay | AS_Jump | nâng cả hai chân 3 cm ở khung 37 đến 41, sau khi đã chạm đất | Đúng | không cấy: 0.00 cm (đoạn bay thật không bị báo nhầm); cấy: 3.00 cm, khung 37 |  |
| keo_gian_thoi_gian | nguồn light slash | kéo giãn không đều (khung 14 ứng 49, khung 20 ứng 61) | Đúng | tìm lại khung nguồn lệch trung vị 0.01, tối đa 0.04; ánh xạ đều lệch tối đa 1.50 |  |

Sai số vị trí xương sau khi xuất rồi nhập lại FBX: tối đa 0.0013 cm.

## So với mốc

| Clip | Phép đo | Mốc | Lần này |
|---|---|---|---|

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
| Lơ lửng | Đạt ≤ 1 cm, Lỗi > 2 cm | Chân thấp nhất của mỗi khung. Không áp cho Run; với Jump và SlashHeavy chỉ xét ngoài đoạn rời đất đến chạm đất đã khai. |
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
| AS_Idle | Cấu trúc | fps và số khung | 30 fps, 180 khung | 30 fps, 180 khung | Đạt |  |  |
| AS_Idle | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Idle | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 36 | skirt_r_01 |
| AS_Idle | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Idle | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 168 | ball_r |
| AS_Idle | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Idle | Vòng lặp | Tư thế khung đầu = cuối | 0.00 (cm/độ) | <= 0.1, lỗi khi > 0.5 | Đạt | 180 | root |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí | 0.12 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | index_03_l: bước nhảy 0.05 cm/khung, lớn nhất trong clip 0.20 |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 0.07 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | cape_04: bước nhảy 0.03 cm/khung, lớn nhất trong clip 0.08 |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, góc | 0.05 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | upperarm_l: bước nhảy 0.09 độ/khung, lớn nhất trong clip 0.89 |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 0.02 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | cape_01: bước nhảy 0.03 độ/khung, lớn nhất trong clip 0.09 |
| AS_Idle | Chân | Trượt chân trái, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 38 | tốc độ 0 cm/s |
| AS_Idle | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 179 |  |
| AS_Idle | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 79 | tốc độ 0 cm/s |
| AS_Idle | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 179 |  |
| AS_Idle | Chân | Đế giày lún sàn | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 74 |  |
| AS_Idle | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 7 |  |
| AS_Idle | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Idle | Chân | Toàn thân dưới sàn (trừ vải) | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 136 |  |
| AS_Idle | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 170 | gập từ 23 đến 24 độ; nguồn 18 đến 19 |
| AS_Idle | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 40 |  |
| AS_Idle | Khớp | Gối trái khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 174 | gập từ 10 đến 21 độ; nguồn 8 đến 20 |
| AS_Idle | Khớp | Khuỷu trái khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 10 | gập từ 16 đến 16 độ; nguồn 12 đến 13 |
| AS_Idle | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 90 |  |
| AS_Idle | Khớp | Gối phải khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 87 | gập từ 40 đến 44 độ; nguồn 9 đến 21 |
| AS_Idle | Khớp | Khuỷu phải khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Giật | Khung nhảy, ngoài đoạn vung | 0.21 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 112 | head nhảy 0.07 cm; 0 chỗ vượt; so với clip nguồn |
| AS_Idle | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 1 độ/khung | <= 45 (1350 độ/s) | Đạt | 105 | upperarm_l |
| AS_Idle | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 23 | pinky_02_r |
| AS_Idle | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 96.0 | hở nhỏ nhất 5.8 cm |
| AS_Idle | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 9.0 | hở nhỏ nhất 3.6 cm |
| AS_Idle | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 168.0 | hở nhỏ nhất 3.8 cm |
| AS_Idle | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 97.0 | thấp nhất 22.5 cm |
| AS_Idle | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 6.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_Idle | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 163 | 0.0 độ, 0.00 cm |
| AS_Idle | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 3.2 độ | <= 12, lỗi khi > 20 | Đạt | 111 | calf_l; xấu nhất 3 độ |
| AS_Idle | Giống nguồn | Hướng đoạn tay trái | 3.8 độ | <= 15, lỗi khi > 28 | Đạt | 99 | upperarm_l; xấu nhất 4 độ |
| AS_Idle | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 26.8 độ | <= 15, lỗi khi > 28 | Cảnh báo | 97 | lowerarm_r; xấu nhất 27 độ |
| AS_Idle | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 0.8 độ | <= 15, lỗi khi > 25 | Đạt | 43 | head, pelvis 0, chest 1, head 1, foot_l 2, foot_r 0 |
| AS_Idle | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.57 lần | <= 1.35, lỗi khi > 1.8 | Cảnh báo |  | ngực xoay: clip 4.6, nguồn 2.9; hông nhấp nhô 0.1/0.1, hông xoay 1.3/1.3, hông nghiêng 0.7/0.7, ngực xoay 4.6/2.9, chân trái vươn 0.8/0.9, tay trái vung 1.6/1.8, chân phải vươn 0.8/0.8, tay phải vung 1.7/1.3 |
| AS_Idle | Giống nguồn | Lệch pha bước và nhịp hông | - |  | Tham khảo |  | không áp dụng: clip không có bước chân (chân vươn 0.8 %, hông nhấp nhô 0.08 % chiều cao hông) |
| AS_Idle | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 49.18 độ | <= 75, lỗi khi > 100 | Đạt | 73 | từ 44 đến 49 độ; nhanh nhất 1 độ/khung |
| AS_Idle | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.50 độ | <= 75, lỗi khi > 100 | Đạt | 7 | từ -22 đến -22 độ; nhanh nhất 0 độ/khung |
| AS_Idle | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 35.27 độ | <= 75, lỗi khi > 100 | Đạt | 126 | từ -35 đến -33 độ; nhanh nhất 0 độ/khung |
| AS_Idle | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 21.98 độ | <= 75, lỗi khi > 100 | Đạt | 95 | từ 19 đến 22 độ; nhanh nhất 0 độ/khung |
| AS_IdlePlant | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_IdlePlant | Cấu trúc | fps và số khung | 30 fps, 210 khung | 30 fps, 210 khung | Đạt |  |  |
| AS_IdlePlant | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_IdlePlant | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 208 | skirt_fl_03 |
| AS_IdlePlant | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_IdlePlant | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 70 | skirt_r_03 |
| AS_IdlePlant | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_IdlePlant | Vòng lặp | Tư thế khung đầu = cuối | 0.00 (cm/độ) | <= 0.1, lỗi khi > 0.5 | Đạt | 210 | root |
| AS_IdlePlant | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí | 0.22 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | lowerarm_l: bước nhảy 0.09 cm/khung, lớn nhất trong clip 0.27 |
| AS_IdlePlant | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 0.22 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | cape_04: bước nhảy 0.09 cm/khung, lớn nhất trong clip 0.14 |
| AS_IdlePlant | Vòng lặp | Vận tốc liên tục qua mối nối, góc | 0.14 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | lowerarm_l: bước nhảy 0.28 độ/khung, lớn nhất trong clip 1.07 |
| AS_IdlePlant | Vòng lặp | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 0.02 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | cape_01: bước nhảy 0.04 độ/khung, lớn nhất trong clip 0.07 |
| AS_IdlePlant | Chân | Trượt chân trái, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 37 | tốc độ 0 cm/s |
| AS_IdlePlant | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 209 |  |
| AS_IdlePlant | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 115 | tốc độ 0 cm/s |
| AS_IdlePlant | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 209 |  |
| AS_IdlePlant | Chân | Đế giày lún sàn | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 73 |  |
| AS_IdlePlant | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 150 |  |
| AS_IdlePlant | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_IdlePlant | Chân | Toàn thân dưới sàn (trừ vải) | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 70 |  |
| AS_IdlePlant | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 70 | gập từ 6 đến 12 độ |
| AS_IdlePlant | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 85 |  |
| AS_IdlePlant | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdlePlant | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 193 | gập từ 13 đến 31 độ |
| AS_IdlePlant | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdlePlant | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 125 | gập từ 27 đến 33 độ |
| AS_IdlePlant | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 77 |  |
| AS_IdlePlant | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdlePlant | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 9 | gập từ 27 đến 49 độ |
| AS_IdlePlant | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdlePlant | Giật | Khung nhảy, ngoài đoạn vung | 0.03 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 186 | lowerarm_l nhảy 0.03 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_IdlePlant | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 3 độ/khung | <= 45 (1350 độ/s) | Đạt | 184 | lowerarm_l |
| AS_IdlePlant | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 52 | pinky_01_l |
| AS_IdlePlant | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdlePlant | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdlePlant | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 0.3 cm |
| AS_IdlePlant | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 71.0 | hở nhỏ nhất 4.5 cm |
| AS_IdlePlant | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdlePlant | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdlePlant | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdlePlant | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 36.0 | thấp nhất 0.4 cm |
| AS_IdlePlant | Kiếm | Tay không nắm quanh cán | 211/211 mẫu, tay cách kiếm tối đa 0.3 cm | <= 1 cm (tay đặt trên đuôi kiếm khi chống) | Đạt | 46.0 |  |
| AS_IdlePlant | Kiếm | Tay lún vào kiếm | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.00 cm |
| AS_IdlePlant | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 112 | 0.0 độ, 0.00 cm |
| AS_IdlePlant | Giống nguồn | So với clip nguồn | - |  | Chưa đo |  | không có clip nguồn tương ứng |
| AS_IdlePlant | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 31.90 độ | <= 75, lỗi khi > 100 | Đạt | 31 | từ 25 đến 32 độ; nhanh nhất 0 độ/khung |
| AS_IdlePlant | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.80 độ | <= 75, lỗi khi > 100 | Đạt | 54 | từ -22 đến -22 độ; nhanh nhất 0 độ/khung |
| AS_IdlePlant | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 16.94 độ | <= 75, lỗi khi > 100 | Đạt | 188 | từ 3 đến 17 độ; nhanh nhất 0 độ/khung |
| AS_IdlePlant | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 15.85 độ | <= 75, lỗi khi > 100 | Đạt | 9 | từ -16 đến -13 độ; nhanh nhất 0 độ/khung |
| AS_IdleToPlant | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_IdleToPlant | Cấu trúc | fps và số khung | 30 fps, 30 khung | 30 fps, 30 khung | Đạt |  |  |
| AS_IdleToPlant | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_IdleToPlant | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 30 | skirt_r_01 |
| AS_IdleToPlant | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_IdleToPlant | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 25 | calf_r |
| AS_IdleToPlant | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_IdleToPlant | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_02_r 0.0, thumb_03_r 0.0, ring_02_l 0.0 |
| AS_IdleToPlant | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | thumb_01_l |
| AS_IdleToPlant | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_l_03 |
| AS_IdleToPlant | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 1.66 cm/khung | <= 3.87 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 0 | hand_r |
| AS_IdleToPlant | Khung nối | Cuối nối AS_IdlePlant khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 30 | khai báo; lệch nhất: index_02_r 0.0, pinky_02_l 0.0, ring_03_r 0.0 |
| AS_IdleToPlant | Khung nối | Cuối nối AS_IdlePlant khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 30 | ball_r |
| AS_IdleToPlant | Khung nối | Cuối nối AS_IdlePlant khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 30 | skirt_fl_02 |
| AS_IdleToPlant | Khung nối | Cuối nối AS_IdlePlant, đổi vận tốc đột ngột | 2.12 cm/khung | <= 3.87 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 30 | calf_l |
| AS_IdleToPlant | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.46 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 21 |  |
| AS_IdleToPlant | Chân | Trượt chân trái, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 9 | tốc độ 0 cm/s |
| AS_IdleToPlant | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.45 cm | <= 2, lỗi khi > 4 | Đạt | 29 |  |
| AS_IdleToPlant | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.53 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 11 |  |
| AS_IdleToPlant | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 14 | tốc độ 0 cm/s |
| AS_IdleToPlant | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.53 cm | <= 2, lỗi khi > 4 | Đạt | 29 |  |
| AS_IdleToPlant | Chân | Đế giày lún sàn | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 13 |  |
| AS_IdleToPlant | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 10 |  |
| AS_IdleToPlant | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_IdleToPlant | Chân | Toàn thân dưới sàn (trừ vải) | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 13 |  |
| AS_IdleToPlant | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 30 | gập từ 8 đến 36 độ |
| AS_IdleToPlant | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 17 |  |
| AS_IdleToPlant | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToPlant | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 10 đến 24 độ |
| AS_IdleToPlant | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToPlant | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 16 đến 42 độ |
| AS_IdleToPlant | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 0 |  |
| AS_IdleToPlant | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToPlant | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 5 | gập từ 29 đến 78 độ |
| AS_IdleToPlant | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToPlant | Giật | Khung nhảy, ngoài đoạn vung | 0.97 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 6 | lowerarm_r nhảy 0.73 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_IdleToPlant | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 16 độ/khung | <= 45 (1350 độ/s) | Đạt | 7 | lowerarm_r |
| AS_IdleToPlant | Giật | Tốc độ quay ngón tay lớn nhất | 36 độ/khung | <= 45 | Đạt | 22 | ring_03_r |
| AS_IdleToPlant | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 1.0 | hở nhỏ nhất 5.4 cm |
| AS_IdleToPlant | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToPlant | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 24.0 | hở nhỏ nhất 0.2 cm |
| AS_IdleToPlant | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 6.0 | hở nhỏ nhất 1.7 cm |
| AS_IdleToPlant | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToPlant | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 2.0 | hở nhỏ nhất 5.2 cm |
| AS_IdleToPlant | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToPlant | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 29.0 | thấp nhất 0.4 cm |
| AS_IdleToPlant | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 3.0 | xét khi mũi trên 1 m/s |
| AS_IdleToPlant | Kiếm | Tay không nắm quanh cán | 7/37 mẫu, tay cách kiếm tối đa 0.5 cm | <= 1 cm (tay đặt trên đuôi kiếm khi chống) | Đạt | 28.0 |  |
| AS_IdleToPlant | Kiếm | Tay lún vào kiếm | 0.20 cm | <= 0.5, lỗi khi > 1 | Đạt | 21.0 | 95% đỉnh lún dưới 0.20 cm |
| AS_IdleToPlant | Giống nguồn | So với clip nguồn | - |  | Chưa đo |  | không có clip nguồn tương ứng |
| AS_IdleToPlant | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 47.12 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ 30 đến 47 độ; nhanh nhất 1 độ/khung |
| AS_IdleToPlant | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.80 độ | <= 75, lỗi khi > 100 | Đạt | 26 | từ -22 đến -22 độ; nhanh nhất 0 độ/khung |
| AS_IdleToPlant | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 56.01 độ | <= 75, lỗi khi > 100 | Đạt | 17 | từ -56 đến 10 độ; nhanh nhất 12 độ/khung |
| AS_IdleToPlant | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 76.89 độ | <= 75, lỗi khi > 100 | Cảnh báo | 10 | từ -77 đến 22 độ; nhanh nhất 16 độ/khung |
| AS_IdleToPlant | Chuỗi nối | AS_Idle khung 0 sang AS_IdleToPlant, trộn 0.1 s: độ nhảy | 1.07 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 3 | hand_r 0.9 cm, +3 khung so với mối nối; không trộn: lowerarm_r 0.5 cm, 0.60 lần |
| AS_IdleToPlant | Chuỗi nối | AS_IdleToPlant khung 30 sang AS_IdlePlant, trộn 0.05 s: độ nhảy | 0.72 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | -1 | calf_l 1.1 cm, -1 khung so với mối nối; không trộn: calf_l 1.1 cm, 0.71 lần |
| AS_IdleToWalk | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | fps và số khung | 30 fps, 18 khung | 30 fps, 18 khung | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 18 | skirt_r_01 |
| AS_IdleToWalk | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_IdleToWalk | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 16 | calf_r |
| AS_IdleToWalk | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_02_r 0.0, thumb_03_r 0.0, ring_02_l 0.0 |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | thumb_01_l |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_l_03 |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 0.39 cm/khung | <= 7.62 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 0 | foot_l |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk khung 14, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 18 | khai báo; lệch nhất: pinky_03_r 0.0, thumb_02_r 0.0, middle_03_l 0.0 |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk khung 14, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 18 | ball_r |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk khung 14, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 18 | skirt_l_03 |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk, đổi vận tốc đột ngột | 1.86 cm/khung | <= 7.62 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 18 | middle_02_l |
| AS_IdleToWalk | Chân | Trượt chân trái, cm/khung | 0.12 | <= 0.5, lỗi khi > 1 | Đạt | 2 | tốc độ 161.83 * (t/0.6000)^1.0720 |
| AS_IdleToWalk | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.83 cm | <= 2, lỗi khi > 4 | Đạt | 17 |  |
| AS_IdleToWalk | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.14 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 2 |  |
| AS_IdleToWalk | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 1 | tốc độ 161.83 * (t/0.6000)^1.0720 |
| AS_IdleToWalk | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.14 cm | <= 2, lỗi khi > 4 | Đạt | 2 |  |
| AS_IdleToWalk | Chân | Đế giày lún sàn | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 0 |  |
| AS_IdleToWalk | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.65 cm | <= 1, lỗi khi > 2 | Đạt | 4 |  |
| AS_IdleToWalk | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_IdleToWalk | Chân | Toàn thân dưới sàn (trừ vải) | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 0 |  |
| AS_IdleToWalk | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 14 | gập từ 20 đến 35 độ |
| AS_IdleToWalk | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 6 |  |
| AS_IdleToWalk | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 10 đến 63 độ |
| AS_IdleToWalk | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 16 đến 63 độ |
| AS_IdleToWalk | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 1 |  |
| AS_IdleToWalk | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 13 | gập từ 39 đến 49 độ |
| AS_IdleToWalk | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Giật | Khung nhảy, ngoài đoạn vung | 0.53 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 14 | foot_r nhảy 0.91 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_IdleToWalk | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 16 độ/khung | <= 45 (1350 độ/s) | Đạt | 13 | calf_r |
| AS_IdleToWalk | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 0 | index_02_r |
| AS_IdleToWalk | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 7.0 | hở nhỏ nhất 5.3 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 4.0 | hở nhỏ nhất 3.6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 11.0 | hở nhỏ nhất 3.6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 9.0 | hở nhỏ nhất 5.2 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 8.0 | thấp nhất 20.2 cm |
| AS_IdleToWalk | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 8.0 | xét khi mũi trên 1 m/s |
| AS_IdleToWalk | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_IdleToWalk | Giống nguồn | So với clip nguồn | - |  | Chưa đo |  | không có clip nguồn tương ứng |
| AS_IdleToWalk | Tốc độ game | Trượt ở play rate 1.1123, màn 30 fps (quy về 30 fps) | 0.04 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 1 | chân phải; 1.2 cm/s; khung đặt/nhấc 0.50; trôi mỗi pha 0.55 cm; đế lún 0.05 cm |
| AS_IdleToWalk | Tốc độ game | Trượt ở play rate 1.1123, màn 47 fps (quy về 30 fps) | 0.06 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 14 | chân trái; 1.8 cm/s; khung đặt/nhấc 0.15; trôi mỗi pha 0.13 cm; đế lún 0.06 cm |
| AS_IdleToWalk | Tốc độ game | Trượt ở play rate 1.1123, màn 60 fps (quy về 30 fps) | 0.11 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 15 | chân trái; 3.2 cm/s; khung đặt/nhấc 0.18; trôi mỗi pha 0.14 cm; đế lún 0.06 cm |
| AS_IdleToWalk | Tốc độ game | Mũi giày quệt sàn sau khi nhấc chân (hở 0,35 đến 0,8 cm) | 1.23 cm/khung, tổng 1.0 cm | <= 1 cm/khung hoặc tổng <= 2 cm; không mang trọng lượng nên cao nhất là Cảnh báo | Đạt | 3 | chân phải |
| AS_IdleToWalk | Tốc độ game | Trượt ở play rate 1.1123, màn 120 fps (quy về 30 fps) | 0.18 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 15 | chân trái; 5.3 cm/s; khung đặt/nhấc 0.34; trôi mỗi pha 0.21 cm; đế lún 0.08 cm |
| AS_IdleToWalk | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 47.12 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ 34 đến 47 độ; nhanh nhất 3 độ/khung |
| AS_IdleToWalk | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 23.50 độ | <= 75, lỗi khi > 100 | Đạt | 18 | từ -24 đến -22 độ; nhanh nhất 0 độ/khung |
| AS_IdleToWalk | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 36.97 độ | <= 75, lỗi khi > 100 | Đạt | 18 | từ -37 đến -29 độ; nhanh nhất 1 độ/khung |
| AS_IdleToWalk | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 21.57 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ 13 đến 22 độ; nhanh nhất 1 độ/khung |
| AS_IdleToWalk | Chuỗi nối | AS_Idle khung 0 sang AS_IdleToWalk, trộn 0.1 s: độ nhảy | 0.26 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 2 | calf_r 0.4 cm, +2 khung so với mối nối; không trộn: calf_r 0.6 cm, 0.38 lần |
| AS_IdleToWalk | Chuỗi nối | AS_IdleToWalk sang AS_Walk khung 14, trộn 0.05 s: độ nhảy | 0.64 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 2 | calf_l 1.0 cm, +2 khung so với mối nối; không trộn: calf_l 1.2 cm, 0.82 lần |
| AS_Jump | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Jump | Cấu trúc | fps và số khung | 30 fps, 52 khung | 30 fps, 52 khung | Đạt |  |  |
| AS_Jump | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Jump | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 16 | calf_r |
| AS_Jump | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Jump | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 33 | foot_r |
| AS_Jump | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Jump | Giống nguồn | Căn thời gian với nguồn | tự căn từng khung | chỉ ghi | Tham khảo |  | thân lệch nguồn 2.3 độ ở giữa clip |
| AS_Jump | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, thumb_03_r 0.0 |
| AS_Jump | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | lowerarm_l |
| AS_Jump | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_fr_02 |
| AS_Jump | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 1.61 cm/khung | <= 14.85 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 0 | middle_02_l |
| AS_Jump | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 52 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, thumb_03_r 0.0 |
| AS_Jump | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 52 | lowerarm_l |
| AS_Jump | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 52 | skirt_fr_02 |
| AS_Jump | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 1.25 cm/khung | <= 14.85 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 52 | calf_r |
| AS_Jump | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.03 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 14 |  |
| AS_Jump | Chân | Trượt chân trái, cm/khung | 0.01 | <= 0.5, lỗi khi > 1 | Đạt | 13 | tốc độ 0 cm/s |
| AS_Jump | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.02 cm | <= 2, lỗi khi > 4 | Đạt | 14 |  |
| AS_Jump | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.02 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 14 |  |
| AS_Jump | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 34 | tốc độ 0 cm/s |
| AS_Jump | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.02 cm | <= 2, lỗi khi > 4 | Đạt | 14 |  |
| AS_Jump | Chân | Đế giày lún sàn | 0.09 cm | <= 0.5, lỗi khi > 1 | Đạt | 13 |  |
| AS_Jump | Chân | Pha cả hai chân rời đất | 21/53 khung, cao nhất 65.6 cm | clip này được phép bay | Tham khảo | 23 |  |
| AS_Jump | Chân | Lơ lửng ngoài đoạn bay: chân thấp nhất cách sàn | 2.37 cm | <= 1, lỗi khi > 2 | Lỗi | 45 | 7 khung trên 1 cm: 6, 7, 8, 44, 45, 46, 47 |
| AS_Jump | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Jump | Chân | Toàn thân dưới sàn (trừ vải) | 0.09 cm | <= 0.5, lỗi khi > 1 | Đạt | 13 |  |
| AS_Jump | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 16 | gập từ 6 đến 110 độ; nguồn 29 đến 109 |
| AS_Jump | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 37 |  |
| AS_Jump | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Jump | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 10 đến 62 độ; nguồn 13 đến 78 |
| AS_Jump | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Jump | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 16 đến 125 độ; nguồn 46 đến 114 |
| AS_Jump | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 5 |  |
| AS_Jump | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Jump | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 40 đến 83 độ; nguồn 4 đến 90 |
| AS_Jump | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Jump | Giật | Khung nhảy, ngoài đoạn vung | 1.48 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Cảnh báo | 16 | calf_l nhảy 3.25 cm; 1 chỗ vượt; so với clip nguồn |
| AS_Jump | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 41 độ/khung | <= 45 (1350 độ/s) | Đạt | 15 | foot_r |
| AS_Jump | Giật | Tốc độ quay ngón tay lớn nhất | 1 độ/khung | <= 45 | Đạt | 5 | pinky_02_l |
| AS_Jump | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 5.9 cm |
| AS_Jump | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Jump | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 18.0 | hở nhỏ nhất 3.6 cm |
| AS_Jump | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 19.0 | hở nhỏ nhất 3.5 cm |
| AS_Jump | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Jump | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Jump | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Jump | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 0.0 | thấp nhất 23.1 cm |
| AS_Jump | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Jump | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_Jump | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 29 | 0.0 độ, 0.00 cm |
| AS_Jump | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 5.9 độ | <= 12, lỗi khi > 20 | Đạt | 50 | thigh_r; xấu nhất 38 độ |
| AS_Jump | Giống nguồn | Hướng đoạn tay trái | 7.1 độ | <= 15, lỗi khi > 28 | Đạt | 5 | upperarm_l; xấu nhất 32 độ |
| AS_Jump | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 45.9 độ | <= 15, lỗi khi > 28 | Lỗi | 37 | lowerarm_r; xấu nhất 69 độ |
| AS_Jump | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 0.8 độ | <= 15, lỗi khi > 25 | Đạt | 52 | chest, pelvis 1, chest 1, head 1, foot_l 6, foot_r 6 |
| AS_Jump | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.41 lần | <= 1.35, lỗi khi > 1.8 | Lỗi |  | chân trái vươn: clip 32.5, nguồn 13.5; hông nhấp nhô 91.5/98.2, hông xoay 52.9/42.1, hông nghiêng 21.8/24.2, ngực xoay 59.3/40.6, chân trái vươn 32.5/13.5, tay trái vung 64.5/43.5, chân phải vươn 44.0/43.4, tay phải vung 24.3/21.4 |
| AS_Jump | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 52.43 độ | <= 75, lỗi khi > 100 | Đạt | 48 | từ -33 đến 52 độ; nhanh nhất 13 độ/khung |
| AS_Jump | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.50 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ -22 đến -17 độ; nhanh nhất 1 độ/khung |
| AS_Jump | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 36.51 độ | <= 75, lỗi khi > 100 | Đạt | 15 | từ -37 đến 22 độ; nhanh nhất 9 độ/khung |
| AS_Jump | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 28.63 độ | <= 75, lỗi khi > 100 | Đạt | 30 | từ 4 đến 29 độ; nhanh nhất 5 độ/khung |
| AS_Jump | Chuỗi nối | Vào clip khi Idle ở khung bất kỳ: lệch góc lớn nhất | 7.8 độ, 2.7 cm | chỉ ghi: trộn vào 0,08 s phải che phần này | Tham khảo | 136 | upperarm_l |
| AS_Jump | Chuỗi nối | AS_Idle khung 0 sang AS_Jump, trộn 0.08 s: độ nhảy | 0.34 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 5 | head 0.5 cm, +5 khung so với mối nối; không trộn: head 0.5 cm, 0.34 lần |
| AS_Jump | Chuỗi nối | AS_Jump khung 52 sang AS_Idle, trộn 0.12 s: độ nhảy | 0.31 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | -1 | calf_r 1.3 cm, -1 khung so với mối nối; không trộn: calf_r 1.3 cm, 0.31 lần |
| AS_PlantToIdle | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_PlantToIdle | Cấu trúc | fps và số khung | 30 fps, 30 khung | 30 fps, 30 khung | Đạt |  |  |
| AS_PlantToIdle | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_PlantToIdle | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 14 | skirt_r_01 |
| AS_PlantToIdle | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_PlantToIdle | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 29 | calf_l |
| AS_PlantToIdle | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_PlantToIdle | Khung nối | Đầu nối AS_IdlePlant khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: pinky_02_l 0.0, ball_l 0.0, pinky_03_r 0.0 |
| AS_PlantToIdle | Khung nối | Đầu nối AS_IdlePlant khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | ring_03_r |
| AS_PlantToIdle | Khung nối | Đầu nối AS_IdlePlant khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_r_03 |
| AS_PlantToIdle | Khung nối | Đầu nối AS_IdlePlant, đổi vận tốc đột ngột | 2.20 cm/khung | <= 3.87 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 0 | calf_l |
| AS_PlantToIdle | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 30 | khai báo; lệch nhất: thumb_02_r 0.0, pinky_03_r 0.0, thumb_03_r 0.0 |
| AS_PlantToIdle | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 30 | ball_l |
| AS_PlantToIdle | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 30 | skirt_r_03 |
| AS_PlantToIdle | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 1.69 cm/khung | <= 3.87 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 30 | hand_r |
| AS_PlantToIdle | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.46 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 8 |  |
| AS_PlantToIdle | Chân | Trượt chân trái, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 19 | tốc độ 0 cm/s |
| AS_PlantToIdle | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.45 cm | <= 2, lỗi khi > 4 | Đạt | 8 |  |
| AS_PlantToIdle | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.53 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 18 |  |
| AS_PlantToIdle | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 15 | tốc độ 0 cm/s |
| AS_PlantToIdle | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.53 cm | <= 2, lỗi khi > 4 | Đạt | 18 |  |
| AS_PlantToIdle | Chân | Đế giày lún sàn | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 8 |  |
| AS_PlantToIdle | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 26 |  |
| AS_PlantToIdle | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_PlantToIdle | Chân | Toàn thân dưới sàn (trừ vải) | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 8 |  |
| AS_PlantToIdle | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 8 đến 36 độ |
| AS_PlantToIdle | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 0 |  |
| AS_PlantToIdle | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_PlantToIdle | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 30 | gập từ 10 đến 24 độ |
| AS_PlantToIdle | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_PlantToIdle | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 30 | gập từ 16 đến 42 độ |
| AS_PlantToIdle | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 22 |  |
| AS_PlantToIdle | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_PlantToIdle | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 25 | gập từ 29 đến 78 độ |
| AS_PlantToIdle | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_PlantToIdle | Giật | Khung nhảy, ngoài đoạn vung | 0.97 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 24 | lowerarm_r nhảy 0.73 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_PlantToIdle | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 16 độ/khung | <= 45 (1350 độ/s) | Đạt | 22 | lowerarm_r |
| AS_PlantToIdle | Giật | Tốc độ quay ngón tay lớn nhất | 36 độ/khung | <= 45 | Đạt | 7 | ring_03_r |
| AS_PlantToIdle | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 29.0 | hở nhỏ nhất 5.4 cm |
| AS_PlantToIdle | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_PlantToIdle | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 6.0 | hở nhỏ nhất 0.2 cm |
| AS_PlantToIdle | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 24.0 | hở nhỏ nhất 1.7 cm |
| AS_PlantToIdle | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_PlantToIdle | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 28.0 | hở nhỏ nhất 5.2 cm |
| AS_PlantToIdle | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_PlantToIdle | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 0.0 | thấp nhất 0.4 cm |
| AS_PlantToIdle | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 16.0 | xét khi mũi trên 1 m/s |
| AS_PlantToIdle | Kiếm | Tay không nắm quanh cán | 7/37 mẫu, tay cách kiếm tối đa 0.5 cm | <= 1 cm (tay đặt trên đuôi kiếm khi chống) | Đạt | 2.0 |  |
| AS_PlantToIdle | Kiếm | Tay lún vào kiếm | 0.20 cm | <= 0.5, lỗi khi > 1 | Đạt | 9.0 | 95% đỉnh lún dưới 0.20 cm |
| AS_PlantToIdle | Giống nguồn | So với clip nguồn | - |  | Chưa đo |  | không có clip nguồn tương ứng |
| AS_PlantToIdle | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 47.12 độ | <= 75, lỗi khi > 100 | Đạt | 30 | từ 30 đến 47 độ; nhanh nhất 1 độ/khung |
| AS_PlantToIdle | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.80 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ -22 đến -22 độ; nhanh nhất 0 độ/khung |
| AS_PlantToIdle | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 56.01 độ | <= 75, lỗi khi > 100 | Đạt | 13 | từ -56 đến 10 độ; nhanh nhất 12 độ/khung |
| AS_PlantToIdle | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 76.89 độ | <= 75, lỗi khi > 100 | Cảnh báo | 20 | từ -77 đến 22 độ; nhanh nhất 16 độ/khung |
| AS_PlantToIdle | Chuỗi nối | AS_IdlePlant khung 0 sang AS_PlantToIdle, trộn 0.1 s: độ nhảy | 0.63 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 5 | hand_r 0.5 cm, +5 khung so với mối nối; không trộn: calf_l 1.1 cm, 0.73 lần |
| AS_PlantToIdle | Chuỗi nối | AS_PlantToIdle khung 30 sang AS_Idle, trộn 0.05 s: độ nhảy | 0.47 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | -1 | hand_r 0.4 cm, -1 khung so với mối nối; không trộn: hand_r 0.4 cm, 0.47 lần |
| AS_Run | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Run | Cấu trúc | fps và số khung | 30 fps, 24 khung | 30 fps, 24 khung | Đạt |  |  |
| AS_Run | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Run | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 7 | skirt_l_02 |
| AS_Run | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Run | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 7 | skirt_fr_03 |
| AS_Run | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Run | Vòng lặp | Tư thế khung đầu = cuối | 0.00 (cm/độ) | <= 0.1, lỗi khi > 0.5 | Đạt | 24 | root |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí | 0.78 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | middle_03_r: bước nhảy 1.09 cm/khung, lớn nhất trong clip 1.40 |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 0.36 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | skirt_r_03: bước nhảy 0.67 cm/khung, lớn nhất trong clip 1.83 |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, góc | 0.59 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | foot_l: bước nhảy 6.82 độ/khung, lớn nhất trong clip 11.58 |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 0.51 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | skirt_r_02: bước nhảy 1.03 độ/khung, lớn nhất trong clip 0.83 |
| AS_Run | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.11 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 7 |  |
| AS_Run | Chân | Trượt chân trái, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 3 | tốc độ 254.7 cm/s |
| AS_Run | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.13 cm | <= 2, lỗi khi > 4 | Đạt | 7 |  |
| AS_Run | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.00 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 12 |  |
| AS_Run | Chân | Trượt chân phải, cm/khung | 0.01 | <= 0.5, lỗi khi > 1 | Đạt | 15 | tốc độ 254.7 cm/s |
| AS_Run | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.01 cm | <= 2, lỗi khi > 4 | Đạt | 17 |  |
| AS_Run | Chân | Tốc độ thật của chân trụ so với khai báo | 0.02 % | <= 5, lỗi khi > 12 | Đạt |  | đo được 255 cm/s, khai báo 254.7 |
| AS_Run | Chân | Đế giày lún sàn | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_Run | Chân | Pha cả hai chân rời đất | 7/25 khung, cao nhất 3.3 cm | clip này được phép bay | Tham khảo | 22 |  |
| AS_Run | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Run | Chân | Toàn thân dưới sàn (trừ vải) | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_Run | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 10 | gập từ 13 đến 75 độ; nguồn 21 đến 80 |
| AS_Run | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 18 |  |
| AS_Run | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 22 | gập từ 50 đến 101 độ; nguồn 50 đến 101 |
| AS_Run | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 21 | gập từ 13 đến 76 độ; nguồn 19 đến 84 |
| AS_Run | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 3 |  |
| AS_Run | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 6 | gập từ 43 đến 71 độ; nguồn 45 đến 99 |
| AS_Run | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Giật | Khung nhảy, ngoài đoạn vung | 1.79 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Cảnh báo | 23 | hand_l nhảy 0.72 cm; 9 chỗ vượt; so với clip nguồn |
| AS_Run | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 27 độ/khung | <= 45 (1350 độ/s) | Đạt | 18 | foot_r |
| AS_Run | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 4 | index_02_r |
| AS_Run | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.6 cm |
| AS_Run | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 4.1 cm |
| AS_Run | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 23.0 | hở nhỏ nhất 5.7 cm |
| AS_Run | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 18.0 | thấp nhất 56.1 cm |
| AS_Run | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Run | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_Run | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 5 | 0.0 độ, 0.00 cm |
| AS_Run | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 8.9 độ | <= 12, lỗi khi > 20 | Đạt | 10 | calf_r; xấu nhất 18 độ |
| AS_Run | Giống nguồn | Hướng đoạn tay trái | 4.5 độ | <= 15, lỗi khi > 28 | Đạt | 16 | upperarm_l; xấu nhất 6 độ |
| AS_Run | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 36.2 độ | <= 15, lỗi khi > 28 | Lỗi | 21 | lowerarm_r; xấu nhất 79 độ |
| AS_Run | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 0.7 độ | <= 15, lỗi khi > 25 | Đạt | 14 | chest, pelvis 0, chest 1, head 0, foot_l 11, foot_r 13 |
| AS_Run | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.47 lần | <= 1.35, lỗi khi > 1.8 | Cảnh báo |  | hông nhấp nhô: clip 6.0, nguồn 8.8; hông nhấp nhô 6.0/8.8, hông xoay 9.8/9.9, hông nghiêng 8.1/8.0, ngực xoay 45.1/45.2, chân trái vươn 69.9/69.9, tay trái vung 52.6/52.7, chân phải vươn 61.7/70.1, tay phải vung 27.2/57.9 |
| AS_Run | Giống nguồn | Lệch pha bước và nhịp hông | 0.0 khung | <= 1, lỗi khi > 2.5 | Đạt |  | hông nhấp nhô +0, chân trái vươn +0, chân phải vươn +0, hông xoay +0 |
| AS_Run | Tốc độ game | Tốc độ gốc x play rate so với tốc độ game | 0.00 % | <= 5, lỗi khi > 12 | Đạt |  | 254.7 x 1.2564 = 320.0, game 320 |
| AS_Run | Tốc độ game | Trượt ở play rate 1.2564, màn 30 fps (quy về 30 fps) | 0.06 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 2 | chân trái; 1.8 cm/s; khung đặt/nhấc 0.04; trôi mỗi pha 0.10 cm; đế lún 0.24 cm |
| AS_Run | Tốc độ game | Trượt ở play rate 1.2564, màn 47 fps (quy về 30 fps) | 0.08 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 3 | chân trái; 2.3 cm/s; khung đặt/nhấc 0.07; trôi mỗi pha 0.06 cm; đế lún 0.27 cm |
| AS_Run | Tốc độ game | Trượt ở play rate 1.2564, màn 60 fps (quy về 30 fps) | 0.14 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 4 | chân trái; 4.3 cm/s; khung đặt/nhấc 0.17; trôi mỗi pha 0.14 cm; đế lún 0.25 cm |
| AS_Run | Tốc độ game | Mũi giày quệt sàn sau khi nhấc chân (hở 0,35 đến 0,8 cm) | 0.69 cm/khung, tổng 0.3 cm | <= 1 cm/khung hoặc tổng <= 2 cm; không mang trọng lượng nên cao nhất là Cảnh báo | Đạt | 7 | chân trái |
| AS_Run | Tốc độ game | Trượt ở play rate 1.2564, màn 120 fps (quy về 30 fps) | 0.27 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 3 | chân trái; 8.1 cm/s; khung đặt/nhấc 0.39; trôi mỗi pha 0.14 cm; đế lún 0.27 cm |
| AS_Run | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 28.78 độ | <= 75, lỗi khi > 100 | Đạt | 22 | từ -8 đến 29 độ; nhanh nhất 8 độ/khung |
| AS_Run | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 31.50 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ -32 đến -32 độ; nhanh nhất 0 độ/khung |
| AS_Run | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 34.60 độ | <= 75, lỗi khi > 100 | Đạt | 10 | từ -35 đến 6 độ; nhanh nhất 7 độ/khung |
| AS_Run | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 32.37 độ | <= 75, lỗi khi > 100 | Đạt | 2 | từ 25 đến 32 độ; nhanh nhất 2 độ/khung |
| AS_Slash | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Slash | Cấu trúc | fps và số khung | 30 fps, 44 khung | 30 fps, 44 khung | Đạt |  |  |
| AS_Slash | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Slash | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 8 | skirt_r_01 |
| AS_Slash | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Slash | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 29 | foot_r |
| AS_Slash | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Slash | Giống nguồn | Căn thời gian với nguồn | tự căn từng khung | chỉ ghi | Tham khảo |  | thân lệch nguồn 1.7 độ ở giữa clip |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, thumb_03_r 0.0 |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | lowerarm_l |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_fr_02 |
| AS_Slash | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 5.67 cm/khung | <= 27.64 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | middle_01_r |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 44 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, thumb_03_r 0.0 |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 44 | lowerarm_l |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 44 | skirt_fr_02 |
| AS_Slash | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 1.18 cm/khung | <= 27.64 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 44 | index_02_l |
| AS_Slash | Chân | Trượt chân trái, cm/khung | 0.01 | <= 0.5, lỗi khi > 1 | Đạt | 17 | tốc độ 0 cm/s |
| AS_Slash | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 43 |  |
| AS_Slash | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 1.19 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 6 |  |
| AS_Slash | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 7 | tốc độ 0 cm/s |
| AS_Slash | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.95 cm | <= 2, lỗi khi > 4 | Đạt | 16 |  |
| AS_Slash | Chân | Đế giày lún sàn | 0.09 cm | <= 0.5, lỗi khi > 1 | Đạt | 17 |  |
| AS_Slash | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 6 |  |
| AS_Slash | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Slash | Chân | Toàn thân dưới sàn (trừ vải) | 0.09 cm | <= 0.5, lỗi khi > 1 | Đạt | 17 |  |
| AS_Slash | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 23 đến 63 độ; nguồn 36 đến 64 |
| AS_Slash | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 8 |  |
| AS_Slash | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 17 | gập từ 6 đến 90 độ; nguồn 2 đến 92 |
| AS_Slash | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 16 đến 65 độ; nguồn 27 đến 88 |
| AS_Slash | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 27 |  |
| AS_Slash | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 22 | gập từ 29 đến 93 độ; nguồn 3 đến 100 |
| AS_Slash | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Giật | Khung nhảy, ngoài đoạn vung | 1.08 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 25 | mui_kiem nhảy 7.00 cm; 0 chỗ vượt; so với clip nguồn |
| AS_Slash | Giật | Khung nhảy, trong đoạn vung | 1.24 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 12 | hand_r nhảy 7.52 cm; 0 chỗ vượt; so với clip nguồn |
| AS_Slash | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 33 độ/khung | <= 45 (1350 độ/s) | Đạt | 14 | upperarm_r |
| AS_Slash | Giật | Tốc độ quay ngón tay lớn nhất | 1 độ/khung | <= 45 | Đạt | 4 | pinky_03_l |
| AS_Slash | Kiếm | Khung mũi nhanh nhất so với notify | 0.00 khung | <= 1, lỗi khi > 2 | Đạt | 14 | đo được khung 14 (42.4 m/s), khai báo 14 |
| AS_Slash | Kiếm | Cạnh chém đi trước, tại khung nhanh nhất | 0.04 độ | <= 25, lỗi khi > 45 | Đạt | 14 | góc giữa hướng bay của lưỡi và cạnh +-X |
| AS_Slash | Kiếm | Cạnh chém đi trước, trung vị cửa sổ vung | 0.68 độ | <= 30, lỗi khi > 45 | Đạt | 13 | khung 12 đến 16, xấu nhất 3 độ |
| AS_Slash | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 1.0 | hở nhỏ nhất 5.6 cm |
| AS_Slash | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 5.83 | hở nhỏ nhất 3.6 cm |
| AS_Slash | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 15.0 | hở nhỏ nhất 1.6 cm |
| AS_Slash | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 1.0 | hở nhỏ nhất 5.5 cm |
| AS_Slash | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 7.12 | thấp nhất 6.5 cm |
| AS_Slash | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Slash | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_Slash | Kiếm | Kiếm xoay/trượt trong bàn tay lúc vung | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 14 | 0.0 độ, 0.00 cm |
| AS_Slash | Kiếm | Đổi chỗ nắm ngoài đoạn vung | 0 độ/khung, 0.0 cm/khung | <= 20 độ và 4 cm mỗi khung | Đạt | 17 |  |
| AS_Slash | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 26.6 độ | <= 12, lỗi khi > 20 | Lỗi | 3 | calf_r; xấu nhất 53 độ |
| AS_Slash | Giống nguồn | Hướng đoạn tay trái | 12.8 độ | <= 15, lỗi khi > 28 | Đạt | 38 | upperarm_l; xấu nhất 58 độ |
| AS_Slash | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 36.3 độ | <= 15, lỗi khi > 28 | Lỗi | 7 | upperarm_r; xấu nhất 84 độ |
| AS_Slash | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 2.3 độ | <= 15, lỗi khi > 25 | Đạt | 43 | pelvis, pelvis 2, chest 2, head 2, foot_l 15, foot_r 38 |
| AS_Slash | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.28 lần | <= 1.35, lỗi khi > 1.8 | Lỗi |  | chân phải vươn: clip 35.2, nguồn 80.4; hông nhấp nhô 12.3/14.0, hông xoay 94.9/108.1, hông nghiêng 14.1/15.7, ngực xoay 127.3/137.5, chân trái vươn 31.6/45.0, tay trái vung 80.1/77.0, chân phải vươn 35.2/80.4, tay phải vung 89.0/89.8 |
| AS_Slash | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 61.77 độ | <= 75, lỗi khi > 100 | Đạt | 8 | từ -18 đến 62 độ; nhanh nhất 12 độ/khung |
| AS_Slash | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.50 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ -22 đến -17 độ; nhanh nhất 1 độ/khung |
| AS_Slash | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 42.57 độ | <= 75, lỗi khi > 100 | Đạt | 25 | từ -33 đến 43 độ; nhanh nhất 14 độ/khung |
| AS_Slash | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 98.84 độ | <= 75, lỗi khi > 100 | Cảnh báo | 7 | từ -99 đến 69 độ; nhanh nhất 28 độ/khung |
| AS_Slash | Chuỗi nối | Vào clip khi Idle ở khung bất kỳ: lệch góc lớn nhất | 7.8 độ, 2.7 cm | chỉ ghi: trộn vào 0,08 s phải che phần này | Tham khảo | 136 | upperarm_l |
| AS_Slash | Chuỗi nối | AS_Idle khung 0 sang AS_Slash, trộn 0.08 s: độ nhảy | 0.72 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 3 | foot_r 3.5 cm, +3 khung so với mối nối; không trộn: foot_r 3.3 cm, 0.67 lần |
| AS_Slash | Chuỗi nối | AS_Slash khung 44 sang AS_Idle, trộn 0.12 s: độ nhảy | 0.05 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 0 | lowerarm_l 0.2 cm, +0 khung so với mối nối; không trộn: lowerarm_l 0.2 cm, 0.06 lần |
| AS_SlashHeavy | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_SlashHeavy | Cấu trúc | fps và số khung | 30 fps, 71 khung | 30 fps, 71 khung | Đạt |  |  |
| AS_SlashHeavy | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_SlashHeavy | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 51 | thigh_r |
| AS_SlashHeavy | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_SlashHeavy | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 22 | foot_r |
| AS_SlashHeavy | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_SlashHeavy | Giống nguồn | Căn thời gian với nguồn | tự căn từng khung | chỉ ghi | Tham khảo |  | thân lệch nguồn 2.1 độ ở giữa clip |
| AS_SlashHeavy | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, thumb_03_r 0.0 |
| AS_SlashHeavy | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | lowerarm_l |
| AS_SlashHeavy | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_fr_02 |
| AS_SlashHeavy | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 4.39 cm/khung | <= 93.31 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | index_03_l |
| AS_SlashHeavy | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 71 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, pinky_03_l 0.0 |
| AS_SlashHeavy | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 71 | lowerarm_l |
| AS_SlashHeavy | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 71 | skirt_fl_02 |
| AS_SlashHeavy | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 2.41 cm/khung | <= 93.31 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 71 | calf_r |
| AS_SlashHeavy | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 2.62 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 4 |  |
| AS_SlashHeavy | Chân | Trượt chân trái, cm/khung | 0.65 | <= 0.5, lỗi khi > 1 | Cảnh báo | 15 | tốc độ bảng theo khung |
| AS_SlashHeavy | Chân | Trôi cộng dồn một pha chạm, chân trái | 2.65 cm | <= 2, lỗi khi > 4 | Cảnh báo | 4 |  |
| AS_SlashHeavy | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 2.48 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 7 |  |
| AS_SlashHeavy | Chân | Trượt chân phải, cm/khung | 0.05 | <= 0.5, lỗi khi > 1 | Đạt | 40 | tốc độ bảng theo khung |
| AS_SlashHeavy | Chân | Trôi cộng dồn một pha chạm, chân phải | 2.29 cm | <= 2, lỗi khi > 4 | Cảnh báo | 13 |  |
| AS_SlashHeavy | Chân | Đế giày lún sàn | 0.08 cm | <= 0.5, lỗi khi > 1 | Đạt | 55 |  |
| AS_SlashHeavy | Chân | Pha cả hai chân rời đất | 22/72 khung, cao nhất 41.5 cm | clip này được phép bay | Tham khảo | 30 |  |
| AS_SlashHeavy | Chân | Lơ lửng ngoài đoạn bay: chân thấp nhất cách sàn | 3.75 cm | <= 1, lỗi khi > 2 | Lỗi | 63 | 7 khung trên 1 cm: 59, 60, 61, 62, 63, 64, 65 |
| AS_SlashHeavy | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_SlashHeavy | Chân | Toàn thân dưới sàn (trừ vải) | 0.08 cm | <= 0.5, lỗi khi > 1 | Đạt | 55 |  |
| AS_SlashHeavy | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 26 | gập từ 23 đến 114 độ; nguồn 1 đến 123 |
| AS_SlashHeavy | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 13 |  |
| AS_SlashHeavy | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashHeavy | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 34 | gập từ 6 đến 113 độ; nguồn -0 đến 99 |
| AS_SlashHeavy | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashHeavy | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 16 đến 114 độ; nguồn 21 đến 113 |
| AS_SlashHeavy | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 59 |  |
| AS_SlashHeavy | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashHeavy | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 58 | gập từ 29 đến 101 độ; nguồn 3 đến 97 |
| AS_SlashHeavy | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashHeavy | Giật | Khung nhảy, ngoài đoạn vung | 1.31 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Cảnh báo | 60 | calf_l nhảy 2.88 cm; 1 chỗ vượt; so với clip nguồn |
| AS_SlashHeavy | Giật | Khung nhảy, trong đoạn vung | 1.24 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 39 | mui_kiem nhảy 37.13 cm; 0 chỗ vượt; so với clip nguồn |
| AS_SlashHeavy | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 50 độ/khung | <= 45 (1350 độ/s) | Cảnh báo | 14 | upperarm_l |
| AS_SlashHeavy | Giật | Tốc độ quay ngón tay lớn nhất | 1 độ/khung | <= 45 | Đạt | 4 | pinky_01_l |
| AS_SlashHeavy | Kiếm | Khung mũi nhanh nhất so với notify | 0.00 khung | <= 1, lỗi khi > 2 | Đạt | 39 | đo được khung 39 (36.3 m/s), khai báo 39 |
| AS_SlashHeavy | Kiếm | Cạnh chém đi trước, tại khung nhanh nhất | 0.33 độ | <= 25, lỗi khi > 45 | Đạt | 39 | góc giữa hướng bay của lưỡi và cạnh +-X |
| AS_SlashHeavy | Kiếm | Cạnh chém đi trước, trung vị cửa sổ vung | 0.91 độ | <= 30, lỗi khi > 45 | Đạt | 37 | khung 37 đến 40, xấu nhất 8 độ |
| AS_SlashHeavy | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 47.0 | hở nhỏ nhất 0.4 cm |
| AS_SlashHeavy | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt | 32.0 | hở nhỏ nhất 3.0 cm |
| AS_SlashHeavy | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 64.0 | hở nhỏ nhất 3.6 cm |
| AS_SlashHeavy | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 10.0 | hở nhỏ nhất 0.6 cm |
| AS_SlashHeavy | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt | 41.0 | hở nhỏ nhất 4.6 cm |
| AS_SlashHeavy | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 1.0 | hở nhỏ nhất 5.8 cm |
| AS_SlashHeavy | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt | 32.0 | hở nhỏ nhất 1.3 cm |
| AS_SlashHeavy | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 46.0 | thấp nhất 10.9 cm |
| AS_SlashHeavy | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 1.0 | xét khi mũi trên 1 m/s |
| AS_SlashHeavy | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 33.8 | 95% đỉnh lún dưới 0.06 cm |
| AS_SlashHeavy | Kiếm | Kiếm xoay/trượt trong bàn tay lúc vung | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 38 | 0.0 độ, 0.00 cm |
| AS_SlashHeavy | Kiếm | Đổi chỗ nắm ngoài đoạn vung | 0 độ/khung, 0.0 cm/khung | <= 20 độ và 4 cm mỗi khung | Đạt | 28 |  |
| AS_SlashHeavy | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 10.1 độ | <= 12, lỗi khi > 20 | Đạt | 71 | thigh_l; xấu nhất 30 độ |
| AS_SlashHeavy | Giống nguồn | Hướng đoạn tay trái | 8.0 độ | <= 15, lỗi khi > 28 | Đạt | 54 | upperarm_l; xấu nhất 30 độ |
| AS_SlashHeavy | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 19.0 độ | <= 15, lỗi khi > 28 | Cảnh báo | 0 | lowerarm_r; xấu nhất 36 độ |
| AS_SlashHeavy | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 0.4 độ | <= 15, lỗi khi > 25 | Đạt | 0 | head, pelvis 0, chest 0, head 0, foot_l 35, foot_r 14 |
| AS_SlashHeavy | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.28 lần | <= 1.35, lỗi khi > 1.8 | Đạt |  | chân trái vươn: clip 66.2, nguồn 84.4; hông nhấp nhô 84.1/91.2, hông xoay 427.7/390.7, hông nghiêng 42.1/42.0, ngực xoay 432.2/401.9, chân trái vươn 66.2/84.4, tay trái vung 123.6/127.2, chân phải vươn 112.5/117.9, tay phải vung 101.2/91.8 |
| AS_SlashHeavy | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 62.50 độ | <= 75, lỗi khi > 100 | Đạt | 16 | từ -62 đến 54 độ; nhanh nhất 54 độ/khung |
| AS_SlashHeavy | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.50 độ | <= 75, lỗi khi > 100 | Đạt | 69 | từ -22 đến -17 độ; nhanh nhất 1 độ/khung |
| AS_SlashHeavy | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 59.93 độ | <= 75, lỗi khi > 100 | Đạt | 41 | từ -60 đến 40 độ; nhanh nhất 30 độ/khung |
| AS_SlashHeavy | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 88.03 độ | <= 75, lỗi khi > 100 | Cảnh báo | 9 | từ -88 đến 37 độ; nhanh nhất 29 độ/khung |
| AS_SlashHeavy | Chuỗi nối | Vào clip khi Idle ở khung bất kỳ: lệch góc lớn nhất | 7.8 độ, 2.7 cm | chỉ ghi: trộn vào 0,08 s phải che phần này | Tham khảo | 136 | upperarm_l |
| AS_SlashHeavy | Chuỗi nối | AS_Idle khung 0 sang AS_SlashHeavy, trộn 0.08 s: độ nhảy | 0.52 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 2 | foot_r 2.6 cm, +2 khung so với mối nối; không trộn: foot_r 2.5 cm, 0.51 lần |
| AS_SlashHeavy | Chuỗi nối | AS_SlashHeavy khung 71 sang AS_Idle, trộn 0.12 s: độ nhảy | 0.22 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 0 | calf_r 1.0 cm, +0 khung so với mối nối; không trộn: calf_r 1.0 cm, 0.22 lần |
| AS_SlashMove | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_SlashMove | Cấu trúc | fps và số khung | 30 fps, 37 khung | 30 fps, 37 khung | Đạt |  |  |
| AS_SlashMove | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_SlashMove | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 8 | skirt_l_01 |
| AS_SlashMove | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_SlashMove | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 9 | skirt_l_03 |
| AS_SlashMove | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_SlashMove | Giống nguồn | Căn thời gian với nguồn | ánh xạ đều | chỉ ghi | Tham khảo |  | thân lệch nguồn 14.9 độ ở giữa clip; thân không bám nguồn nên không căn từng khung được, số lệch nguồn chỉ là ước lượng |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: pinky_03_l 0.0, middle_03_l 0.0, ring_03_l 0.0 |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | ring_03_r |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_r_03 |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.39 cm/khung | <= 27.56 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | ball_r |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 37 | khai báo; lệch nhất: pinky_03_l 0.0, middle_03_l 0.0, ring_03_l 0.0 |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 37 | ring_03_r |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 37 | skirt_r_03 |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk, đổi vận tốc đột ngột | 5.33 cm/khung | <= 27.56 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 37 | ball_r |
| AS_SlashMove | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.10 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 2 |  |
| AS_SlashMove | Chân | Trượt chân trái, cm/khung | 0.10 | <= 0.5, lỗi khi > 1 | Đạt | 1 | tốc độ 0 cm/s |
| AS_SlashMove | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.28 cm | <= 2, lỗi khi > 4 | Đạt | 36 |  |
| AS_SlashMove | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 6 | tốc độ 0 cm/s |
| AS_SlashMove | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 36 |  |
| AS_SlashMove | Chân | Đế giày lún sàn | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 15 |  |
| AS_SlashMove | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 30 |  |
| AS_SlashMove | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_SlashMove | Chân | Toàn thân dưới sàn (trừ vải) | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 15 |  |
| AS_SlashMove | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 3 | gập từ 14 đến 66 độ; nguồn 36 đến 64 |
| AS_SlashMove | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 11 |  |
| AS_SlashMove | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 17 | gập từ 6 đến 90 độ; nguồn 2 đến 91 |
| AS_SlashMove | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 12 | gập từ 14 đến 65 độ; nguồn 27 đến 88 |
| AS_SlashMove | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 30 |  |
| AS_SlashMove | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 23 | gập từ 30 đến 95 độ; nguồn 3 đến 101 |
| AS_SlashMove | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Giật | Khung nhảy, ngoài đoạn vung | 1.14 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 25 | mui_kiem nhảy 7.44 cm; 0 chỗ vượt; so với clip nguồn |
| AS_SlashMove | Giật | Khung nhảy, trong đoạn vung | 1.47 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Cảnh báo | 12 | hand_r nhảy 7.56 cm; 3 chỗ vượt; so với clip nguồn |
| AS_SlashMove | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 32 độ/khung | <= 45 (1350 độ/s) | Đạt | 14 | upperarm_r |
| AS_SlashMove | Giật | Tốc độ quay ngón tay lớn nhất | 1 độ/khung | <= 45 | Đạt | 6 | pinky_02_l |
| AS_SlashMove | Kiếm | Khung mũi nhanh nhất so với notify | 0.00 khung | <= 1, lỗi khi > 2 | Đạt | 14 | đo được khung 14 (42.3 m/s), khai báo 14 |
| AS_SlashMove | Kiếm | Cạnh chém đi trước, tại khung nhanh nhất | 0.17 độ | <= 25, lỗi khi > 45 | Đạt | 14 | góc giữa hướng bay của lưỡi và cạnh +-X |
| AS_SlashMove | Kiếm | Cạnh chém đi trước, trung vị cửa sổ vung | 1.38 độ | <= 30, lỗi khi > 45 | Đạt | 13 | khung 12 đến 16, xấu nhất 3 độ |
| AS_SlashMove | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_SlashMove | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_SlashMove | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.6 cm |
| AS_SlashMove | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 2.75 | hở nhỏ nhất 1.5 cm |
| AS_SlashMove | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_SlashMove | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_SlashMove | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_SlashMove | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 7.75 | thấp nhất 6.1 cm |
| AS_SlashMove | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_SlashMove | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_SlashMove | Kiếm | Kiếm xoay/trượt trong bàn tay lúc vung | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 8 | 0.0 độ, 0.00 cm |
| AS_SlashMove | Kiếm | Đổi chỗ nắm ngoài đoạn vung | 0 độ/khung, 0.0 cm/khung | <= 20 độ và 4 cm mỗi khung | Đạt | 7 |  |
| AS_SlashMove | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 49.8 độ | <= 12, lỗi khi > 20 | Lỗi | 9 | thigh_r; xấu nhất 67 độ |
| AS_SlashMove | Giống nguồn | Hướng đoạn tay trái | 19.5 độ | <= 15, lỗi khi > 28 | Cảnh báo | 0 | upperarm_l; xấu nhất 79 độ |
| AS_SlashMove | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 31.0 độ | <= 15, lỗi khi > 28 | Lỗi | 6 | upperarm_r; xấu nhất 93 độ |
| AS_SlashMove | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 19.1 độ | <= 15, lỗi khi > 25 | Cảnh báo | 37 | chest, pelvis 16, chest 19, head 13, foot_l 28, foot_r 36 |
| AS_SlashMove | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 3.91 lần | <= 1.35, lỗi khi > 1.8 | Lỗi |  | chân phải vươn: clip 20.9, nguồn 81.9; hông nhấp nhô 10.9/14.0, hông xoay 56.6/109.2, hông nghiêng 7.7/15.6, ngực xoay 88.1/137.1, chân trái vươn 20.6/44.4, tay trái vung 75.9/76.3, chân phải vươn 20.9/81.9, tay phải vung 87.1/90.1 |
| AS_SlashMove | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 60.60 độ | <= 75, lỗi khi > 100 | Đạt | 8 | từ -18 đến 61 độ; nhanh nhất 13 độ/khung |
| AS_SlashMove | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 23.50 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ -24 đến -17 độ; nhanh nhất 1 độ/khung |
| AS_SlashMove | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 50.84 độ | <= 75, lỗi khi > 100 | Đạt | 12 | từ -51 đến 45 độ; nhanh nhất 16 độ/khung |
| AS_SlashMove | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 98.31 độ | <= 75, lỗi khi > 100 | Cảnh báo | 7 | từ -98 đến 70 độ; nhanh nhất 24 độ/khung |
| AS_SlashMove | Chuỗi nối | AS_Walk khung 0 sang AS_SlashMove, trộn 0.1 s: độ nhảy | 0.33 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 3 | hand_r 1.8 cm, +3 khung so với mối nối; không trộn: head 0.4 cm, 0.25 lần |
| AS_SlashMove | Chuỗi nối | AS_SlashMove khung 37 sang AS_Walk, trộn 0.12 s: độ nhảy | 0.24 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 2 | pelvis 0.3 cm, +2 khung so với mối nối; không trộn: calf_r 1.3 cm, 0.29 lần |
| AS_Walk | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Walk | Cấu trúc | fps và số khung | 30 fps, 28 khung | 30 fps, 28 khung | Đạt |  |  |
| AS_Walk | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Walk | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 16 | skirt_l_02 |
| AS_Walk | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Walk | Cấu trúc | Độ dài xương so với SK | 0.001 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 13 | calf_r |
| AS_Walk | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Walk | Vòng lặp | Tư thế khung đầu = cuối | 0.00 (cm/độ) | <= 0.1, lỗi khi > 0.5 | Đạt | 28 | root |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí | 1.20 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | thigh_r: bước nhảy 1.07 cm/khung, lớn nhất trong clip 0.90 |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 1.28 lần | <= 1.2, lỗi khi > 1.6 | Cảnh báo | 0 | skirt_fr_02: bước nhảy 1.27 cm/khung, lớn nhất trong clip 0.99 |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, góc | 0.72 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | hand_r: bước nhảy 1.51 độ/khung, lớn nhất trong clip 2.08 |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 0.61 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | skirt_b_03: bước nhảy 1.82 độ/khung, lớn nhất trong clip 2.98 |
| AS_Walk | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.15 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 0 |  |
| AS_Walk | Chân | Trượt chân trái, cm/khung | 0.11 | <= 0.5, lỗi khi > 1 | Đạt | 1 | tốc độ 161.8 cm/s |
| AS_Walk | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.38 cm | <= 2, lỗi khi > 4 | Đạt | 14 |  |
| AS_Walk | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.14 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 14 |  |
| AS_Walk | Chân | Trượt chân phải, cm/khung | 0.01 | <= 0.5, lỗi khi > 1 | Đạt | 24 | tốc độ 161.8 cm/s |
| AS_Walk | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.02 cm | <= 2, lỗi khi > 4 | Đạt | 27 |  |
| AS_Walk | Chân | Tốc độ thật của chân trụ so với khai báo | 0.02 % | <= 5, lỗi khi > 12 | Đạt |  | đo được 162 cm/s, khai báo 161.8 |
| AS_Walk | Chân | Đế giày lún sàn | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_Walk | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.65 cm | <= 1, lỗi khi > 2 | Đạt | 2 |  |
| AS_Walk | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Walk | Chân | Toàn thân dưới sàn (trừ vải) | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_Walk | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 8 | gập từ 23 đến 63 độ; nguồn 21 đến 71 |
| AS_Walk | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 21 |  |
| AS_Walk | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 1 | gập từ 23 đến 67 độ; nguồn 24 đến 66 |
| AS_Walk | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 1 | gập từ 23 đến 64 độ; nguồn 18 đến 68 |
| AS_Walk | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 21 |  |
| AS_Walk | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 21 | gập từ 34 đến 52 độ; nguồn 28 đến 50 |
| AS_Walk | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Giật | Khung nhảy, ngoài đoạn vung | 1.51 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Cảnh báo | 15 | calf_l nhảy 1.19 cm; 7 chỗ vượt; so với clip nguồn |
| AS_Walk | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 19 độ/khung | <= 45 (1350 độ/s) | Đạt | 4 | ball_r |
| AS_Walk | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 27 | index_02_r |
| AS_Walk | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 25.0 | hở nhỏ nhất 5.7 cm |
| AS_Walk | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.6 cm |
| AS_Walk | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.5 cm |
| AS_Walk | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 25.0 | hở nhỏ nhất 5.6 cm |
| AS_Walk | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 20.0 | thấp nhất 24.6 cm |
| AS_Walk | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Walk | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_Walk | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 20 | 0.0 độ, 0.00 cm |
| AS_Walk | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 4.4 độ | <= 12, lỗi khi > 20 | Đạt | 17 | calf_l; xấu nhất 12 độ |
| AS_Walk | Giống nguồn | Hướng đoạn tay trái | 5.4 độ | <= 15, lỗi khi > 28 | Đạt | 1 | upperarm_l; xấu nhất 6 độ |
| AS_Walk | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 26.9 độ | <= 15, lỗi khi > 28 | Cảnh báo | 15 | upperarm_r; xấu nhất 36 độ |
| AS_Walk | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 0.0 độ | <= 15, lỗi khi > 25 | Đạt | 27 | pelvis, pelvis 0, chest 0, head 0, foot_l 5, foot_r 7 |
| AS_Walk | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.26 lần | <= 1.35, lỗi khi > 1.8 | Đạt |  | hông nhấp nhô: clip 5.2, nguồn 4.1; hông nhấp nhô 5.2/4.1, hông xoay 14.7/14.7, hông nghiêng 11.6/11.6, ngực xoay 11.1/11.1, chân trái vươn 67.6/75.4, tay trái vung 44.2/47.3, chân phải vươn 72.6/80.8, tay phải vung 14.4/47.3 |
| AS_Walk | Giống nguồn | Lệch pha bước và nhịp hông | 0.0 khung | <= 1, lỗi khi > 2.5 | Đạt |  | hông nhấp nhô +0, chân trái vươn +0, chân phải vươn +0, hông xoay +0 |
| AS_Walk | Tốc độ game | Tốc độ gốc x play rate so với tốc độ game | 0.00 % | <= 5, lỗi khi > 12 | Đạt |  | 161.8 x 1.1125 = 180.0, game 180 |
| AS_Walk | Tốc độ game | Trượt ở play rate 1.1125, màn 30 fps (quy về 30 fps) | 0.02 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 26 | chân phải; 0.7 cm/s; khung đặt/nhấc 0.06; trôi mỗi pha 0.04 cm; đế lún 0.08 cm |
| AS_Walk | Tốc độ game | Trượt ở play rate 1.1125, màn 47 fps (quy về 30 fps) | 0.04 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 19 | chân phải; 1.2 cm/s; khung đặt/nhấc 0.15; trôi mỗi pha 0.12 cm; đế lún 0.09 cm |
| AS_Walk | Tốc độ game | Trượt ở play rate 1.1125, màn 60 fps (quy về 30 fps) | 0.07 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 22 | chân phải; 2.0 cm/s; khung đặt/nhấc 0.18; trôi mỗi pha 0.12 cm; đế lún 0.09 cm |
| AS_Walk | Tốc độ game | Mũi giày quệt sàn sau khi nhấc chân (hở 0,35 đến 0,8 cm) | 0.56 cm/khung, tổng 0.3 cm | <= 1 cm/khung hoặc tổng <= 2 cm; không mang trọng lượng nên cao nhất là Cảnh báo | Đạt | 14 | chân trái |
| AS_Walk | Tốc độ game | Trượt ở play rate 1.1125, màn 120 fps (quy về 30 fps) | 0.11 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 23 | chân phải; 3.2 cm/s; khung đặt/nhấc 0.23; trôi mỗi pha 0.12 cm; đế lún 0.09 cm |
| AS_Walk | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 42.47 độ | <= 75, lỗi khi > 100 | Đạt | 10 | từ 23 đến 42 độ; nhanh nhất 4 độ/khung |
| AS_Walk | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 23.50 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ -24 đến -24 độ; nhanh nhất 0 độ/khung |
| AS_Walk | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 39.31 độ | <= 75, lỗi khi > 100 | Đạt | 17 | từ -39 đến -29 độ; nhanh nhất 3 độ/khung |
| AS_Walk | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 17.75 độ | <= 75, lỗi khi > 100 | Đạt | 16 | từ 14 đến 18 độ; nhanh nhất 1 độ/khung |
| AS_WalkToIdle | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_WalkToIdle | Cấu trúc | fps và số khung | 30 fps, 20 khung | 30 fps, 20 khung | Đạt |  |  |
| AS_WalkToIdle | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_WalkToIdle | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 5 | skirt_l_02 |
| AS_WalkToIdle | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_WalkToIdle | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 5 | foot_r |
| AS_WalkToIdle | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_WalkToIdle | Giống nguồn | Căn thời gian với nguồn | tự căn từng khung | chỉ ghi | Tham khảo |  | thân lệch nguồn 3.2 độ ở giữa clip |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: pinky_03_l 0.0, middle_03_l 0.0, ring_02_l 0.0 |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | ring_02_r |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_fl_02 |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.98 cm/khung | <= 3.96 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | ring_01_l |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 20 | khai báo; lệch nhất: pinky_03_r 0.0, ring_02_l 0.0, pinky_03_l 0.0 |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 20 | ball_r |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 20 | skirt_l_03 |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 0.60 cm/khung | <= 3.96 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 20 | lowerarm_r |
| AS_WalkToIdle | Chân | Trượt chân trái, cm/khung | 0.18 | <= 0.5, lỗi khi > 1 | Đạt | 2 | tốc độ 161.83 * (1 - t/0.6667)^2.8932 |
| AS_WalkToIdle | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.85 cm | <= 2, lỗi khi > 4 | Đạt | 19 |  |
| AS_WalkToIdle | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.00 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 15 |  |
| AS_WalkToIdle | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 17 | tốc độ 161.83 * (1 - t/0.6667)^2.8932 |
| AS_WalkToIdle | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 19 |  |
| AS_WalkToIdle | Chân | Đế giày lún sàn | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_WalkToIdle | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.68 cm | <= 1, lỗi khi > 2 | Đạt | 1 |  |
| AS_WalkToIdle | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_WalkToIdle | Chân | Toàn thân dưới sàn (trừ vải) | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_WalkToIdle | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 23 đến 31 độ; nguồn 15 đến 29 |
| AS_WalkToIdle | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 0 |  |
| AS_WalkToIdle | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 10 đến 32 độ; nguồn 7 đến 33 |
| AS_WalkToIdle | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 16 đến 63 độ; nguồn 20 đến 73 |
| AS_WalkToIdle | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 18 |  |
| AS_WalkToIdle | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 40 đến 52 độ; nguồn 22 đến 33 |
| AS_WalkToIdle | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Giật | Khung nhảy, ngoài đoạn vung | 1.10 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 5 | head nhảy 0.36 cm; 0 chỗ vượt; so với clip nguồn |
| AS_WalkToIdle | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 14 độ/khung | <= 45 (1350 độ/s) | Đạt | 4 | ball_r |
| AS_WalkToIdle | Giật | Tốc độ quay ngón tay lớn nhất | 1 độ/khung | <= 45 | Đạt | 2 | pinky_01_l |
| AS_WalkToIdle | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 20.0 | hở nhỏ nhất 5.9 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 5.0 | hở nhỏ nhất 3.5 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 20.0 | thấp nhất 23.1 cm |
| AS_WalkToIdle | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 300.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_WalkToIdle | Kiếm | Tay lún vào kiếm | 0.06 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.06 cm |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 9.3 độ | <= 12, lỗi khi > 20 | Đạt | 9 | thigh_r; xấu nhất 12 độ |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn tay trái | 10.0 độ | <= 15, lỗi khi > 28 | Đạt | 0 | lowerarm_l; xấu nhất 21 độ |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 22.4 độ | <= 15, lỗi khi > 28 | Cảnh báo | 8 | lowerarm_r; xấu nhất 28 độ |
| AS_WalkToIdle | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 9.6 độ | <= 15, lỗi khi > 25 | Đạt | 0 | head, pelvis 3, chest 4, head 10, foot_l 21, foot_r 23 |
| AS_WalkToIdle | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 3.88 lần | <= 1.35, lỗi khi > 1.8 | Lỗi |  | hông xoay: clip 2.3, nguồn 8.8; hông nhấp nhô 6.3/6.2, hông xoay 2.3/8.8, hông nghiêng 6.6/4.8, ngực xoay 9.7/8.7, chân trái vươn 22.4/36.6, tay trái vung 38.9/14.7, chân phải vươn 36.2/42.8, tay phải vung 9.4/19.1 |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 30 fps (quy về 30 fps) | 0.16 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 6 | chân trái; 4.7 cm/s; khung đặt/nhấc 0.15; trôi mỗi pha 0.36 cm; đế lún 0.00 cm |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 47 fps (quy về 30 fps) | 0.13 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 7 | chân trái; 3.9 cm/s; khung đặt/nhấc 0.19; trôi mỗi pha 0.34 cm; đế lún 0.01 cm |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 60 fps (quy về 30 fps) | 0.17 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 6 | chân trái; 5.0 cm/s; khung đặt/nhấc 0.20; trôi mỗi pha 0.36 cm; đế lún 0.01 cm |
| AS_WalkToIdle | Tốc độ game | Mũi giày quệt sàn sau khi nhấc chân (hở 0,35 đến 0,8 cm) | 0.25 cm/khung, tổng 0.9 cm | <= 1 cm/khung hoặc tổng <= 2 cm; không mang trọng lượng nên cao nhất là Cảnh báo | Đạt | 4 | chân trái |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 120 fps (quy về 30 fps) | 0.27 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 6 | chân trái; 8.1 cm/s; khung đặt/nhấc 0.22; trôi mỗi pha 0.38 cm; đế lún 0.01 cm |
| AS_WalkToIdle | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 48.14 độ | <= 75, lỗi khi > 100 | Đạt | 7 | từ 26 đến 48 độ; nhanh nhất 6 độ/khung |
| AS_WalkToIdle | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 23.50 độ | <= 75, lỗi khi > 100 | Đạt | 0 | từ -24 đến -17 độ; nhanh nhất 2 độ/khung |
| AS_WalkToIdle | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 33.46 độ | <= 75, lỗi khi > 100 | Đạt | 20 | từ -33 đến -21 độ; nhanh nhất 4 độ/khung |
| AS_WalkToIdle | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 21.57 độ | <= 75, lỗi khi > 100 | Đạt | 20 | từ -0 đến 22 độ; nhanh nhất 5 độ/khung |
| AS_WalkToIdle | Chuỗi nối | AS_Walk khung 0 sang AS_WalkToIdle, trộn 0.12 s: độ nhảy | 1.19 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 3 | hand_l 0.9 cm, +3 khung so với mối nối; không trộn: hand_l 1.3 cm, 1.56 lần |
| AS_WalkToIdle | Chuỗi nối | AS_WalkToIdle khung 20 sang AS_Idle, trộn 0.05 s: độ nhảy | 0.15 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 0 | lowerarm_r 0.1 cm, +0 khung so với mối nối; không trộn: lowerarm_r 0.1 cm, 0.15 lần |

## Độ giật theo xương (jerk hiệu dụng, m/s³)

| Clip | pelvis | chest | head | hand_l | hand_r | foot_l | foot_r | lowerarm_l | lowerarm_r | calf_l | calf_r | mui_kiem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AS_Idle | 1 (nguồn 1) | 3 (nguồn 1) | 9 (nguồn 1) | 8 (nguồn 3) | 6 (nguồn 2) | 0 (nguồn 0) | 0 (nguồn 0) | 13 (nguồn 11) | 6 (nguồn 3) | 1 (nguồn 1) | 1 (nguồn 1) | 11 |
| AS_IdlePlant | 1 | 3 | 7 | 1 | 0 | 0 | 0 | 8 | 6 | 3 | 1 | 0 |
| AS_IdleToPlant | 41 | 41 | 41 | 41 | 313 | 68 | 68 | 41 | 301 | 221 | 158 | 282 |
| AS_IdleToWalk | 99 | 96 | 102 | 116 | 118 | 66 | 633 | 108 | 126 | 139 | 348 | 133 |
| AS_Jump | 367 (nguồn 600) | 396 (nguồn 689) | 635 (nguồn 1013) | 1055 (nguồn 1765) | 526 (nguồn 1394) | 769 (nguồn 764) | 971 (nguồn 936) | 809 (nguồn 1196) | 509 (nguồn 1299) | 945 (nguồn 887) | 1000 (nguồn 970) | 718 |
| AS_PlantToIdle | 41 | 41 | 41 | 41 | 313 | 68 | 68 | 41 | 301 | 221 | 158 | 282 |
| AS_Run | 365 (nguồn 332) | 390 (nguồn 356) | 383 (nguồn 353) | 550 (nguồn 525) | 129 (nguồn 646) | 521 (nguồn 612) | 650 (nguồn 689) | 430 (nguồn 418) | 349 (nguồn 429) | 500 (nguồn 497) | 499 (nguồn 620) | 138 |
| AS_Slash | 160 (nguồn 293) | 172 (nguồn 282) | 329 (nguồn 330) | 1031 (nguồn 1872) | 2036 (nguồn 2095) | 83 (nguồn 126) | 917 (nguồn 1461) | 627 (nguồn 1137) | 1253 (nguồn 1713) | 183 (nguồn 228) | 519 (nguồn 815) | 9576 |
| AS_SlashHeavy | 232 (nguồn 326) | 248 (nguồn 332) | 399 (nguồn 392) | 1202 (nguồn 1254) | 1155 (nguồn 988) | 910 (nguồn 1106) | 900 (nguồn 844) | 871 (nguồn 799) | 699 (nguồn 859) | 884 (nguồn 784) | 1197 (nguồn 1291) | 7277 |
| AS_SlashMove | 180 (nguồn 160) | 218 (nguồn 137) | 433 (nguồn 176) | 1094 (nguồn 1183) | 2220 (nguồn 1834) | 102 (nguồn 146) | 22 (nguồn 987) | 631 (nguồn 845) | 1340 (nguồn 1434) | 330 (nguồn 201) | 244 (nguồn 713) | 11056 |
| AS_Walk | 150 (nguồn 151) | 142 (nguồn 147) | 146 (nguồn 142) | 178 (nguồn 165) | 42 (nguồn 170) | 353 (nguồn 342) | 483 (nguồn 503) | 207 (nguồn 217) | 139 (nguồn 197) | 514 (nguồn 423) | 446 (nguồn 316) | 53 |
| AS_WalkToIdle | 99 (nguồn 164) | 140 (nguồn 152) | 169 (nguồn 143) | 192 (nguồn 221) | 180 (nguồn 208) | 179 (nguồn 70) | 293 (nguồn 536) | 142 (nguồn 161) | 183 (nguồn 167) | 158 (nguồn 123) | 288 (nguồn 226) | 209 |

## Chạy lại

```
python anims/kiem/script/a10_qa_chay.py --clip <thư mục clip> --ra <thư mục kết quả> [--moc ketqua.json cũ] [--tu_kiem]
```
Đầu vào (sha256, 12 ký tự): SK b61fd6beaeb6, v3 191767caa4cd, kiem 9e883ff56346, toc 3fe23aa6d027, bo_kiem 3e98eb443a. Thời gian chạy 113 s.
