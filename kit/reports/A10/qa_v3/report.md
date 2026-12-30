# Kiểm animation A10, 2026-12-23 21:02:30

Bộ clip: `<tam>/claude/s/762023681366/scratchpad/qa/dot1` (bộ `v3`), đo trên bản chép. Người kiểm không dựng clip. Chưa kiểm trong UE.

## Nhận định của người kiểm

> **Đính chính sau lượt SUA 1.** Bản đầu của báo cáo này so AS_Slash với nguồn theo ánh xạ thời gian đều, trong khi clip kéo giãn không đều. Số lệch bắp tay phải 16 đến 38° là sai; số đúng là 5 đến 16°. Các bảng dưới đã đo lại bằng ánh xạ tự căn. Lỗi bật ngược ở khung 21 không phụ thuộc ánh xạ nên giữ nguyên. Trong bảng máy, hai dòng AS_Slash hướng tay phải 78,2° và tay trái 40,4° bị thổi lên: từ khung 22 clip đã rời nguồn để về AS_Idle nên không còn khung nguồn đúng để so. Chỉ dùng số ở khung 9 đến 21. Bộ clip đo ở đây là bản trước SUA 1; bản mới ở `../qa_v3_sua1/`.

### Kết luận từng clip

| Clip | Kết luận | Lý do |
|---|---|---|
| AS_Idle | Đạt có cảnh báo | Ngực xoay 4,6° so với nguồn 2,9° (người làm khai cố ý nhân 2). |
| AS_Walk | Đạt có cảnh báo | Tay kiếm lệch nguồn 26,9° (tay xách kiếm). calf_l khung 15 nhảy 1,2 cm, nhỏ. Váy ở mối lặp 1,28 lần, chỉ là ước lượng trên lưới v3. |
| AS_Run | Đạt có cảnh báo | Tay kiếm lệch nguồn 36,2°. Hông nhấp nhô 6,0 so với nguồn 8,8 % chiều cao hông: chạy bằng hơn nguồn khoảng một phần ba, ghi chép người làm không nhắc. |
| AS_IdleToWalk | Đạt | Không có clip nguồn để so. |
| AS_WalkToIdle | Đạt có cảnh báo | Khung 1 đến 4, chân phải (ball_r) lướt là là trên sàn. |
| AS_Slash | **Phải sửa** | Kiếm bật ngược ở khung 21. |

### Việc phải sửa

1. **AS_Slash, khung 20 đến 22, xương lowerarm_r (rồi upperarm_r, hand_r).** Mũi kiếm đang bay 31,4 cm/khung thì đổi hướng 162° đúng ở khung 21 và bay ngược lại 19,8 cm/khung. Khuỷu quay 1,4°/khung ở bước 20 sang 21, nhảy lên 28,3°/khung ở bước 21 sang 22. Đây là chỗ clip rời nguồn để về AS_Idle: cẳng tay lệch nguồn 7° ở khung 21, 29° ở khung 22, 51° ở khung 23. Cần cho đoạn trộn về bắt đầu êm hơn (khoảng khung 18 đến 25). Người làm không nêu lỗi này. Ảnh: `AS_Slash_xau_nhat.png`, `AS_Slash_dai_khung_ben.png`.

### Việc nên sửa

1. **AS_WalkToIdle, khung 1 đến 4, foot_r và ball_r:** mũi giày đã nhấc 0,6 cm nhưng còn lướt 2,3 cm/khung, tổng 4,2 cm. Chân trụ là chân trái nên không phải trượt chân trụ; váy che gần hết khi nhìn ngang.
2. **Cả 6 clip, index_01_r đến index_03_r:** ngón trỏ cong ra ngoài, đốt giữa cách cán 2,1 cm, đầu ngón cách 0,6 cm. Ảnh: `ngon_tro_ho_can.png`.
3. **AS_Slash, khung 1 sang 2, lowerarm_r và hand_r:** cẳng tay vặn 36° trong một khung (nguồn nhanh nhất 21°). Đoạn này nằm trong 0,08 s trộn vào nên có thể không thấy; cần xem trong UE.

### Bảy mục Lỗi trong lượt tự chạy của người làm

| Mục | Người làm nói | Kết luận | Số tự đo |
|---|---|---|---|
| Idle, lệch pha hông 32 khung | báo nhầm | Đồng ý | Hông chỉ lên xuống 0,09 cm, không có bước chân để so pha. Bộ kiểm đã sửa. |
| Slash, mũi kiếm nhảy 31,4 cm ở khung 14 | báo nhầm | Đồng ý | Gắn kiếm ảo cùng độ dài vào tay clip nguồn: nguồn cũng nhảy 31,6 cm ở đúng khung 14. |
| Slash, hướng chân 21,6° | cố ý | Đồng ý | Trung vị khung 8 đến 25 là 2,1 đến 2,4°. |
| Slash, biên độ chân phải 2,34 lần | cố ý | Đồng ý | Trên 2 lần; hai đầu clip phải về thế AS_Idle. |
| Slash, hướng tay phải 46° | cố ý, lúc chém 8 đến 18° | Đồng ý (đã đính chính) | Khung 12 đến 20: bắp tay lệch 5 đến 16° (5° ở khung chém 14), cẳng tay 10 đến 18°. |
| Run, tay phải 36° | cố ý | Đồng ý | 36,2°, xấu nhất 79° ở khung 21; kiếm cách sàn 56 cm, không cắt gì. |
| WalkToIdle, hông xoay 2,3 so với 8,8° | cố ý | Đồng ý | Khung 4 đến 13 góc xoay hông lệch nguồn tối đa 0,6°. Tính cả ba trục thì tối đa 2,3° ở khung 13. |

"Cố ý" chỉ giải thích nguyên nhân. Tay kiếm khác nguồn nhiều như vậy có hợp mắt hay không là quyết định của chủ dự án.

### Trượt chân ở tốc độ game (màn 60 fps, quy về 30 fps)

| Clip | Play rate | Tốc độ | Trượt chân trụ | Trôi mỗi lần chạm |
|---|---|---|---|---|
| AS_Walk | 1,1125 | 180 cm/s | 0,07 cm/khung | 0,12 cm |
| AS_Run | 1,2564 | 320 cm/s | 0,14 cm/khung | 0,14 cm |
| AS_IdleToWalk | 1,1123 | theo đường cong | 0,11 cm/khung | 0,14 cm |
| AS_WalkToIdle | 1,1123 | theo đường cong | 0,17 cm/khung | 0,36 cm |

Đo thêm ở 30, 47 và 120 fps: cao nhất 0,27 cm/khung, ngưỡng đạt 0,5. Nếu quên đặt play rate: đi trượt 0,64, chạy trượt 2,26 cm/khung.

**Lưu ý cho A15:** mô phỏng trộn giữa đi và chạy (180 đến 320 cm/s, cùng pha chân trái chạm đất) cho thấy ở mức trộn 25 đến 75 % đế giày lún 2,2 đến 3,9 cm và trượt 1,6 đến 2,5 cm/khung. Từng clip riêng thì không sao. Cần IK chân, hoặc chuyển nhanh giữa hai clip.

### Khung nối, xoắn, kiếm

- Mọi cặp nối khai báo trùng tư thế: lệch 0,00° và 0,00 cm. AS_Slash vào có mũi kiếm chạy ngay từ khung đầu; với trộn 0,08 s độ nhảy là 1,30 lần, sát mép ngưỡng đạt 1,3, nên không rút ngắn thời gian trộn. Vào chém khi AS_Idle đang ở pha khác khung 0 thì lệch tối đa 7,8° và 2,7 cm, phần trộn phải che.
- Xoắn bắp tay khớp số người làm khai trong 0,1° ở cả 6 clip, cao nhất 61,8° (Slash, trái). Cẳng tay: số người làm khai chỉ tính lowerarm. Tính cả cổ tay, tay phải của Slash tới 90° ở khung 6 đến 9 (khai 58,5°); ảnh cận không thấy giáp tay bị thắt. Năm clip kia tối đa 32,4°.
- Kiếm không cắt thân, đầu, tay, váy, khăn, tóc và sàn ở cả 6 clip. Thấp nhất 7,3 cm trên sàn (Slash khung 7).

### Thay đổi ở bộ kiểm trong lượt này

- Mức nền của mũi kiếm giờ lấy từ kiếm ảo gắn vào clip nguồn, không còn là hằng số 13 cm. Theo cách cũ khung 21 chỉ 1,03 lần và sẽ lọt; khi đo mốc cũ, AS_Slash chưa có nguồn nên vẫn dùng hằng số. Kết luận khung 21 dựa thêm vào góc đổi hướng và tốc độ khuỷu, không chỉ vào tỉ lệ này.
- Phép trượt theo play rate lúc đầu báo Lỗi cho WalkToIdle (2,3 cm/khung) và IdleToWalk (1,36). Dò từng khung thấy đó là chân đã nhấc 0,35 đến 0,8 cm, nên tôi tách thành phép "quệt sàn", cao nhất là Cảnh báo.
- Thêm phép xoắn tay, chuỗi nối có trộn và ba lỗi cấy mới. Tự kiểm: mọi lỗi cấy đều bị bắt, đối chứng không báo nhầm.

### Chưa kiểm

- Chưa chạy trong UE. Trộn và play rate là mô phỏng bằng số.
- Váy, khăn, xích đo trên lưới v3 74 xương nên chỉ là ước lượng; chờ bản 142 xương.

## Tổng hợp

| Clip | Khung | Xương | Lưới đo | Lỗi | Cảnh báo | Chưa đo | Kết luận | Ảnh |
|---|---|---|---|---|---|---|---|---|
| AS_Idle | 180 | 74 | v3 tạm | 0 | 2 | 0 | Đạt, có cảnh báo | [AS_Idle_xau_nhat.png](AS_Idle_xau_nhat.png) |
| AS_IdleToWalk | 18 | 74 | v3 tạm | 0 | 0 | 1 | Đạt | [AS_IdleToWalk_xau_nhat.png](AS_IdleToWalk_xau_nhat.png) |
| AS_Run | 24 | 74 | v3 tạm | 1 | 2 | 0 | **Lỗi** | [AS_Run_xau_nhat.png](AS_Run_xau_nhat.png) |
| AS_Slash | 40 | 74 | v3 tạm | 4 | 3 | 0 | **Lỗi** | [AS_Slash_xau_nhat.png](AS_Slash_xau_nhat.png) |
| AS_Walk | 28 | 74 | v3 tạm | 0 | 3 | 0 | Đạt, có cảnh báo | [AS_Walk_xau_nhat.png](AS_Walk_xau_nhat.png) |
| AS_WalkToIdle | 20 | 74 | v3 tạm | 1 | 3 | 0 | **Lỗi** | [AS_WalkToIdle_xau_nhat.png](AS_WalkToIdle_xau_nhat.png) |

## Lỗi

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_Run | Hướng đoạn tay phải (tay kiếm) | 36.2 độ | <= 15, lỗi khi > 28 | 21 | lowerarm_r; xấu nhất 79 độ |
| AS_Slash | Khung nhảy, ngoài đoạn vung | 2.07 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 21 | mui_kiem nhảy 13.43 cm; 2 chỗ vượt; so với clip nguồn |
| AS_Slash | Hướng đoạn tay trái | 40.4 độ | <= 15, lỗi khi > 28 | 40 | lowerarm_l; xấu nhất 100 độ |
| AS_Slash | Hướng đoạn tay phải (tay kiếm) | 78.2 độ | <= 15, lỗi khi > 28 | 37 | lowerarm_r; xấu nhất 109 độ |
| AS_Slash | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.18 lần | <= 1.35, lỗi khi > 1.8 |  | chân phải vươn: clip 35.2, nguồn 76.8; hông nhấp nhô 12.3/12.1, hông xoay 85.8/90.8, hông nghiêng 14.1/15.7, ngực xoay 118.2/124.0, chân trái vươn 24.6/27.4, tay trái vung 76.9/77.0, chân phải vươn 35.2/76.8, tay phải vung 84.1/89.9 |
| AS_WalkToIdle | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 3.88 lần | <= 1.35, lỗi khi > 1.8 |  | hông xoay: clip 2.3, nguồn 8.8; hông nhấp nhô 6.3/6.2, hông xoay 2.3/8.8, hông nghiêng 6.6/4.9, ngực xoay 9.7/8.6, chân trái vươn 22.4/36.9, tay trái vung 38.9/14.8, chân phải vươn 36.2/42.7, tay phải vung 9.4/19.4 |

## Cảnh báo

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_Idle | Hướng đoạn tay phải (tay kiếm) | 26.8 độ | <= 15, lỗi khi > 28 | 97 | lowerarm_r; xấu nhất 27 độ |
| AS_Idle | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.57 lần | <= 1.35, lỗi khi > 1.8 |  | ngực xoay: clip 4.6, nguồn 2.9; hông nhấp nhô 0.1/0.1, hông xoay 1.3/1.3, hông nghiêng 0.7/0.7, ngực xoay 4.6/2.9, chân trái vươn 0.8/0.9, tay trái vung 1.6/1.8, chân phải vươn 0.8/0.8, tay phải vung 1.7/1.3 |
| AS_Run | Khung nhảy, ngoài đoạn vung | 1.79 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 23 | hand_l nhảy 0.72 cm; 9 chỗ vượt; so với clip nguồn |
| AS_Run | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.47 lần | <= 1.35, lỗi khi > 1.8 |  | hông nhấp nhô: clip 6.0, nguồn 8.8; hông nhấp nhô 6.0/8.8, hông xoay 9.8/9.9, hông nghiêng 8.1/8.0, ngực xoay 45.1/45.2, chân trái vươn 69.9/69.9, tay trái vung 52.6/52.7, chân phải vươn 61.7/70.1, tay phải vung 27.2/57.9 |
| AS_Slash | Đầu nối AS_Idle, đổi vận tốc đột ngột | 11.03 cm/khung | <= 28.59 (gia tốc lớn nhất trong clip) và <= 3 | 0 | index_02_r |
| AS_Slash | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 17.4 độ | <= 12, lỗi khi > 20 | 3 | calf_r; xấu nhất 53 độ |
| AS_Slash | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 89.98 độ | <= 75, lỗi khi > 100 | 7 | từ -90 đến 57 độ; nhanh nhất 36 độ/khung |
| AS_Walk | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 1.28 lần | <= 1.2, lỗi khi > 1.6 | 0 | skirt_fr_02: bước nhảy 1.27 cm/khung, lớn nhất trong clip 0.99 |
| AS_Walk | Khung nhảy, ngoài đoạn vung | 1.51 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 15 | calf_l nhảy 1.19 cm; 7 chỗ vượt; so với clip nguồn |
| AS_Walk | Hướng đoạn tay phải (tay kiếm) | 26.9 độ | <= 15, lỗi khi > 28 | 15 | upperarm_r; xấu nhất 36 độ |
| AS_WalkToIdle | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.98 cm/khung | <= 3.94 (gia tốc lớn nhất trong clip) và <= 3 | 0 | ring_01_l |
| AS_WalkToIdle | Hướng đoạn tay phải (tay kiếm) | 21.9 độ | <= 15, lỗi khi > 28 | 8 | lowerarm_r; xấu nhất 28 độ |
| AS_WalkToIdle | Mũi giày quệt sàn sau khi nhấc chân (hở 0,35 đến 0,8 cm) | 2.32 cm/khung, tổng 4.2 cm | <= 1 cm/khung hoặc tổng <= 2 cm; không mang trọng lượng nên cao nhất là Cảnh báo | 2 | chân phải |

## Chưa đo được

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_IdleToWalk | So với clip nguồn | - |  |  | không có clip nguồn tương ứng |

## Tự kiểm bộ đo

Lỗi được cấy vào clip, xuất ra FBX thật rồi nhập lại và đo như clip thường. Hàng đối chứng không sửa gì và phải không phát sinh lỗi mới.

| Lỗi cấy | Clip | Cách làm | Bắt được | Bằng chứng | Phép khác cũng báo |
|---|---|---|---|---|---|
| doi_chung | AS_Walk | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| doi_chung | AS_Slash | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| doi_chung | AS_Run | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| doi_chung | AS_Idle | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| dau_17_do | AS_Slash | xoay đầu 17°, tăng dần trong 8 khung cuối | Đúng | Cuối nối AS_Idle khung 0, góc = 17.00 độ (trước: 0.00 độ) |  |
| truot_chan | AS_Walk | quay đùi trái 6° trong pha trụ | Đúng | Trượt chân trái, cm/khung = 1.27 (trước: 0.11); Trôi cộng dồn một pha chạm, chân trái = 4.16 cm (trước: 0.38 cm) | Đế giày lún sàn, Toàn thân dưới sàn (trừ vải) |
| kiem_qua_than | AS_Slash | bẻ cổ tay cho lưỡi quét qua bụng | Đúng | Kiếm cắt thân và giáp = 33/175 mẫu, 337 cặp mặt (trước: 0) | Khung nhảy, trong đoạn vung, Khung mũi nhanh nhất so với notify, Cạnh chém đi trước, tại khung nhanh nhất, Kiếm cắt cẳng tay phải |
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
| keo_gian_thoi_gian | nguồn light slash | kéo giãn không đều (khung 14 ứng 49, khung 20 ứng 61) | Đúng | tìm lại khung nguồn lệch trung vị 0.01, tối đa 0.04; ánh xạ đều lệch tối đa 1.50 |  |

Sai số vị trí xương sau khi xuất rồi nhập lại FBX: tối đa 0.0013 cm.

## So với mốc

| Clip | Phép đo | Mốc | Lần này |
|---|---|---|---|
| AS_IdleToWalk | Cuối nối AS_Walk, đổi vận tốc đột ngột | 3.54 cm/khung (Cảnh báo) | 1.86 cm/khung (Đạt) |
| AS_IdleToWalk | Trôi cộng dồn một pha chạm, chân trái | 2.01 cm (Cảnh báo) | 0.83 cm (Đạt) |
| AS_IdleToWalk | Khung nhảy, ngoài đoạn vung | 2.33 lần mức tự nhiên (Lỗi) | 0.53 lần mức tự nhiên (Đạt) |
| AS_Run | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 1.20 lần (Cảnh báo) | 0.51 lần (Đạt) |
| AS_Run | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 15.4 độ (Tham khảo) | 8.9 độ (Đạt) |
| AS_Run | Hướng đoạn tay trái | 28.1 độ (Tham khảo) | 4.5 độ (Đạt) |
| AS_Run | Hướng đoạn tay phải (tay kiếm) | 38.8 độ (Tham khảo) | 36.2 độ (Lỗi) |
| AS_Run | Quay hông, ngực, đầu so với nguồn (trung vị) | 20.8 độ (Tham khảo) | 0.7 độ (Đạt) |
| AS_Run | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.82 lần (Tham khảo) | 1.47 lần (Cảnh báo) |
| AS_Run | Lệch pha bước và nhịp hông | 4.0 khung (Tham khảo) | 0.0 khung (Đạt) |
| AS_Slash | Đầu nối AS_Idle, đổi vận tốc đột ngột | 1.63 cm/khung (Đạt) | 11.03 cm/khung (Cảnh báo) |
| AS_Slash | Trượt chân phải, cm/khung | 0.76 (Cảnh báo) | 0.01 (Đạt) |
| AS_Slash | Khung nhảy, ngoài đoạn vung | 1.01 lần mức tự nhiên (Đạt) | 2.07 lần mức tự nhiên (Lỗi) |
| AS_Slash | Khung nhảy, trong đoạn vung | 1.92 lần mức tự nhiên (Lỗi) | 1.25 lần mức tự nhiên (Đạt) |
| AS_Slash | Đổi chỗ nắm ngoài đoạn vung | 41 độ/khung, 17.3 cm/khung (Cảnh báo) | 0 độ/khung, 0.0 cm/khung (Đạt) |
| AS_Slash | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 26.3 độ (Tham khảo) | 17.4 độ (Cảnh báo) |
| AS_Slash | Hướng đoạn tay trái | 41.7 độ (Tham khảo) | 40.4 độ (Lỗi) |
| AS_Slash | Hướng đoạn tay phải (tay kiếm) | 73.6 độ (Tham khảo) | 78.2 độ (Lỗi) |
| AS_Slash | Quay hông, ngực, đầu so với nguồn (trung vị) | 32.0 độ (Tham khảo) | 9.8 độ (Đạt) |
| AS_Slash | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 5.90 lần (Tham khảo) | 2.18 lần (Lỗi) |
| AS_Walk | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 0.73 lần (Đạt) | 1.28 lần (Cảnh báo) |
| AS_Walk | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 1.21 lần (Cảnh báo) | 0.61 lần (Đạt) |
| AS_Walk | Khung nhảy, ngoài đoạn vung | 1.97 lần mức tự nhiên (Lỗi) | 1.51 lần mức tự nhiên (Cảnh báo) |
| AS_Walk | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 8.9 độ (Tham khảo) | 4.4 độ (Đạt) |
| AS_Walk | Hướng đoạn tay trái | 10.7 độ (Tham khảo) | 5.4 độ (Đạt) |
| AS_Walk | Hướng đoạn tay phải (tay kiếm) | 26.2 độ (Tham khảo) | 26.9 độ (Cảnh báo) |
| AS_Walk | Quay hông, ngực, đầu so với nguồn (trung vị) | 8.6 độ (Tham khảo) | 0.0 độ (Đạt) |
| AS_Walk | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 5.12 lần (Tham khảo) | 1.26 lần (Đạt) |
| AS_Walk | Lệch pha bước và nhịp hông | 0.0 khung (Tham khảo) | 0.0 khung (Đạt) |
| AS_WalkToIdle | Đầu nối AS_Walk, đổi vận tốc đột ngột | 2.34 cm/khung (Đạt) | 5.98 cm/khung (Cảnh báo) |
| AS_WalkToIdle | Khung nhảy, ngoài đoạn vung | 2.33 lần mức tự nhiên (Lỗi) | 1.10 lần mức tự nhiên (Đạt) |
| AS_WalkToIdle | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 9.3 độ (Tham khảo) | 9.3 độ (Đạt) |
| AS_WalkToIdle | Hướng đoạn tay trái | 13.1 độ (Tham khảo) | 10.0 độ (Đạt) |
| AS_WalkToIdle | Hướng đoạn tay phải (tay kiếm) | 76.2 độ (Tham khảo) | 21.9 độ (Cảnh báo) |
| AS_WalkToIdle | Quay hông, ngực, đầu so với nguồn (trung vị) | 31.4 độ (Tham khảo) | 9.6 độ (Đạt) |
| AS_WalkToIdle | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.92 lần (Tham khảo) | 3.88 lần (Lỗi) |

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
| AS_Idle | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 23 | index_02_r |
| AS_Idle | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 96.0 | hở nhỏ nhất 5.8 cm |
| AS_Idle | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_Idle | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 168.0 | hở nhỏ nhất 3.8 cm |
| AS_Idle | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 97.0 | thấp nhất 22.5 cm |
| AS_Idle | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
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
| AS_IdleToWalk | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | fps và số khung | 30 fps, 18 khung | 30 fps, 18 khung | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 18 | skirt_r_01 |
| AS_IdleToWalk | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_IdleToWalk | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 16 | calf_r |
| AS_IdleToWalk | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_02_r 0.0, thumb_03_r 0.0, index_03_r 0.0 |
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
| AS_IdleToWalk | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 11.0 | hở nhỏ nhất 3.6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 9.0 | hở nhỏ nhất 5.2 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 8.0 | thấp nhất 20.2 cm |
| AS_IdleToWalk | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 8.0 | xét khi mũi trên 1 m/s |
| AS_IdleToWalk | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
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
| AS_Run | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_Run | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 4.1 cm |
| AS_Run | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 23.0 | hở nhỏ nhất 5.7 cm |
| AS_Run | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 18.0 | thấp nhất 56.1 cm |
| AS_Run | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Run | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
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
| AS_Slash | Cấu trúc | fps và số khung | 30 fps, 40 khung | 30 fps, 40 khung | Đạt |  |  |
| AS_Slash | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Slash | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 8 | skirt_r_01 |
| AS_Slash | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Slash | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 28 | foot_r |
| AS_Slash | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, thumb_03_r 0.0 |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | lowerarm_l |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_fr_02 |
| AS_Slash | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 11.03 cm/khung | <= 28.59 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | index_02_r |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 40 | khai báo; lệch nhất: thumb_02_r 0.0, middle_03_l 0.0, thumb_03_r 0.0 |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 40 | lowerarm_l |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 40 | skirt_fr_02 |
| AS_Slash | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 0.98 cm/khung | <= 28.59 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 40 | index_02_r |
| AS_Slash | Chân | Trượt chân trái, cm/khung | 0.01 | <= 0.5, lỗi khi > 1 | Đạt | 16 | tốc độ 0 cm/s |
| AS_Slash | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 39 |  |
| AS_Slash | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 1.19 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 6 |  |
| AS_Slash | Chân | Trượt chân phải, cm/khung | 0.01 | <= 0.5, lỗi khi > 1 | Đạt | 16 | tốc độ 0 cm/s |
| AS_Slash | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.31 cm | <= 2, lỗi khi > 4 | Đạt | 17 |  |
| AS_Slash | Chân | Đế giày lún sàn | 0.09 cm | <= 0.5, lỗi khi > 1 | Đạt | 17 |  |
| AS_Slash | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 8 |  |
| AS_Slash | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Slash | Chân | Toàn thân dưới sàn (trừ vải) | 0.09 cm | <= 0.5, lỗi khi > 1 | Đạt | 17 |  |
| AS_Slash | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 23 đến 63 độ; nguồn 36 đến 64 |
| AS_Slash | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 8 |  |
| AS_Slash | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 17 | gập từ 6 đến 90 độ; nguồn 2 đến 91 |
| AS_Slash | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 16 đến 64 độ; nguồn 27 đến 88 |
| AS_Slash | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 26 |  |
| AS_Slash | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 19 | gập từ 29 đến 78 độ; nguồn 3 đến 88 |
| AS_Slash | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Giật | Khung nhảy, ngoài đoạn vung | 2.07 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Lỗi | 21 | mui_kiem nhảy 13.43 cm; 2 chỗ vượt; so với clip nguồn |
| AS_Slash | Giật | Khung nhảy, trong đoạn vung | 1.25 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 12 | hand_r nhảy 7.55 cm; 0 chỗ vượt; so với clip nguồn |
| AS_Slash | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 33 độ/khung | <= 45 (1350 độ/s) | Đạt | 14 | upperarm_r |
| AS_Slash | Giật | Tốc độ quay ngón tay lớn nhất | 1 độ/khung | <= 45 | Đạt | 4 | pinky_03_l |
| AS_Slash | Kiếm | Khung mũi nhanh nhất so với notify | 0.00 khung | <= 1, lỗi khi > 2 | Đạt | 14 | đo được khung 14 (42.4 m/s), khai báo 14 |
| AS_Slash | Kiếm | Cạnh chém đi trước, tại khung nhanh nhất | 0.04 độ | <= 25, lỗi khi > 45 | Đạt | 14 | góc giữa hướng bay của lưỡi và cạnh +-X |
| AS_Slash | Kiếm | Cạnh chém đi trước, trung vị cửa sổ vung | 0.68 độ | <= 30, lỗi khi > 45 | Đạt | 13 | khung 12 đến 16, xấu nhất 3 độ |
| AS_Slash | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 5.9 cm |
| AS_Slash | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_Slash | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 15.0 | hở nhỏ nhất 2.1 cm |
| AS_Slash | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 7.0 | thấp nhất 7.3 cm |
| AS_Slash | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Slash | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
| AS_Slash | Kiếm | Kiếm xoay/trượt trong bàn tay lúc vung | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 14 | 0.0 độ, 0.00 cm |
| AS_Slash | Kiếm | Đổi chỗ nắm ngoài đoạn vung | 0 độ/khung, 0.0 cm/khung | <= 20 độ và 4 cm mỗi khung | Đạt | 25 |  |
| AS_Slash | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 17.4 độ | <= 12, lỗi khi > 20 | Cảnh báo | 3 | calf_r; xấu nhất 53 độ |
| AS_Slash | Giống nguồn | Hướng đoạn tay trái | 40.4 độ | <= 15, lỗi khi > 28 | Lỗi | 40 | lowerarm_l; xấu nhất 100 độ |
| AS_Slash | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 78.2 độ | <= 15, lỗi khi > 28 | Lỗi | 37 | lowerarm_r; xấu nhất 109 độ |
| AS_Slash | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 9.8 độ | <= 15, lỗi khi > 25 | Đạt | 40 | chest, pelvis 7, chest 10, head 5, foot_l 14, foot_r 8 |
| AS_Slash | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.18 lần | <= 1.35, lỗi khi > 1.8 | Lỗi |  | chân phải vươn: clip 35.2, nguồn 76.8; hông nhấp nhô 12.3/12.1, hông xoay 85.8/90.8, hông nghiêng 14.1/15.7, ngực xoay 118.2/124.0, chân trái vươn 24.6/27.4, tay trái vung 76.9/77.0, chân phải vươn 35.2/76.8, tay phải vung 84.1/89.9 |
| AS_Slash | Xoắn tay | Bắp tay trái xoắn so với tư thế nghỉ | 61.77 độ | <= 75, lỗi khi > 100 | Đạt | 8 | từ -9 đến 62 độ; nhanh nhất 12 độ/khung |
| AS_Slash | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) trái xoắn so với tư thế nghỉ | 21.50 độ | <= 75, lỗi khi > 100 | Đạt | 39 | từ -22 đến -17 độ; nhanh nhất 1 độ/khung |
| AS_Slash | Xoắn tay | Bắp tay phải xoắn so với tư thế nghỉ | 42.75 độ | <= 75, lỗi khi > 100 | Đạt | 23 | từ -34 đến 43 độ; nhanh nhất 16 độ/khung |
| AS_Slash | Xoắn tay | Cẳng tay (khuỷu tới cổ tay) phải xoắn so với tư thế nghỉ | 89.98 độ | <= 75, lỗi khi > 100 | Cảnh báo | 7 | từ -90 đến 57 độ; nhanh nhất 36 độ/khung |
| AS_Slash | Chuỗi nối | Vào chém khi Idle ở khung bất kỳ: lệch góc lớn nhất | 7.8 độ, 2.7 cm | chỉ ghi: trộn vào 0,08 s phải che phần này | Tham khảo | 136 | upperarm_l |
| AS_Slash | Chuỗi nối | AS_Idle khung 0 sang AS_Slash, trộn 0.08 s: độ nhảy | 1.30 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 1 | mũi kiếm 16.8 cm, +1 khung so với mối nối; không trộn: foot_r 3.3 cm, 0.67 lần |
| AS_Slash | Chuỗi nối | AS_Slash khung 40 sang AS_Idle, trộn 0.12 s: độ nhảy | 0.05 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | -2 | lowerarm_l 0.2 cm, -2 khung so với mối nối; không trộn: lowerarm_l 0.2 cm, 0.05 lần |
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
| AS_Walk | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_Walk | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.5 cm |
| AS_Walk | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 25.0 | hở nhỏ nhất 5.6 cm |
| AS_Walk | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 20.0 | thấp nhất 24.6 cm |
| AS_Walk | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Walk | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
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
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: pinky_03_l 0.0, middle_03_l 0.0, ring_02_l 0.0 |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | index_03_r |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_fl_02 |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.98 cm/khung | <= 3.94 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | ring_01_l |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 20 | khai báo; lệch nhất: pinky_03_r 0.0, ring_02_l 0.0, pinky_03_l 0.0 |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 20 | ball_r |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 20 | skirt_l_03 |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 0.60 cm/khung | <= 3.94 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 20 | lowerarm_r |
| AS_WalkToIdle | Chân | Trượt chân trái, cm/khung | 0.18 | <= 0.5, lỗi khi > 1 | Đạt | 2 | tốc độ 161.83 * (1 - t/0.6667)^2.8932 |
| AS_WalkToIdle | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.85 cm | <= 2, lỗi khi > 4 | Đạt | 19 |  |
| AS_WalkToIdle | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 1.41 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 1 |  |
| AS_WalkToIdle | Chân | Trượt chân phải, cm/khung | 0.39 | <= 0.5, lỗi khi > 1 | Đạt | 0 | tốc độ 161.83 * (1 - t/0.6667)^2.8932 |
| AS_WalkToIdle | Chân | Trôi cộng dồn một pha chạm, chân phải | 1.78 cm | <= 2, lỗi khi > 4 | Đạt | 1 |  |
| AS_WalkToIdle | Chân | Đế giày lún sàn | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_WalkToIdle | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.66 cm | <= 1, lỗi khi > 2 | Đạt | 4 |  |
| AS_WalkToIdle | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_WalkToIdle | Chân | Toàn thân dưới sàn (trừ vải) | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_WalkToIdle | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 23 đến 31 độ; nguồn 15 đến 29 |
| AS_WalkToIdle | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 0 |  |
| AS_WalkToIdle | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 10 đến 32 độ; nguồn 7 đến 33 |
| AS_WalkToIdle | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 16 đến 62 độ; nguồn 20 đến 73 |
| AS_WalkToIdle | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 18 |  |
| AS_WalkToIdle | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 40 đến 52 độ; nguồn 22 đến 34 |
| AS_WalkToIdle | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Giật | Khung nhảy, ngoài đoạn vung | 1.10 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 5 | head nhảy 0.36 cm; 0 chỗ vượt; so với clip nguồn |
| AS_WalkToIdle | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 14 độ/khung | <= 45 (1350 độ/s) | Đạt | 4 | ball_r |
| AS_WalkToIdle | Giật | Tốc độ quay ngón tay lớn nhất | 1 độ/khung | <= 45 | Đạt | 2 | pinky_01_l |
| AS_WalkToIdle | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 20.0 | hở nhỏ nhất 5.9 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 5.0 | hở nhỏ nhất 3.5 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 20.0 | thấp nhất 23.1 cm |
| AS_WalkToIdle | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_WalkToIdle | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 1.0 | 95% đỉnh lún dưới 0.15 cm |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 9.3 độ | <= 12, lỗi khi > 20 | Đạt | 2 | thigh_r; xấu nhất 13 độ |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn tay trái | 10.0 độ | <= 15, lỗi khi > 28 | Đạt | 0 | lowerarm_l; xấu nhất 21 độ |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 21.9 độ | <= 15, lỗi khi > 28 | Cảnh báo | 8 | lowerarm_r; xấu nhất 28 độ |
| AS_WalkToIdle | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 9.6 độ | <= 15, lỗi khi > 25 | Đạt | 0 | head, pelvis 3, chest 4, head 10, foot_l 21, foot_r 23 |
| AS_WalkToIdle | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 3.88 lần | <= 1.35, lỗi khi > 1.8 | Lỗi |  | hông xoay: clip 2.3, nguồn 8.8; hông nhấp nhô 6.3/6.2, hông xoay 2.3/8.8, hông nghiêng 6.6/4.9, ngực xoay 9.7/8.6, chân trái vươn 22.4/36.9, tay trái vung 38.9/14.8, chân phải vươn 36.2/42.7, tay phải vung 9.4/19.4 |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 30 fps (quy về 30 fps) | 0.16 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 6 | chân trái; 4.7 cm/s; khung đặt/nhấc 0.15; trôi mỗi pha 0.36 cm; đế lún 0.00 cm |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 47 fps (quy về 30 fps) | 0.13 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 7 | chân trái; 3.9 cm/s; khung đặt/nhấc 0.19; trôi mỗi pha 0.34 cm; đế lún 0.01 cm |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 60 fps (quy về 30 fps) | 0.17 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 6 | chân trái; 5.0 cm/s; khung đặt/nhấc 0.23; trôi mỗi pha 0.36 cm; đế lún 0.01 cm |
| AS_WalkToIdle | Tốc độ game | Mũi giày quệt sàn sau khi nhấc chân (hở 0,35 đến 0,8 cm) | 2.32 cm/khung, tổng 4.2 cm | <= 1 cm/khung hoặc tổng <= 2 cm; không mang trọng lượng nên cao nhất là Cảnh báo | Cảnh báo | 2 | chân phải |
| AS_WalkToIdle | Tốc độ game | Trượt ở play rate 1.1123, màn 120 fps (quy về 30 fps) | 0.27 cm/khung | <= 0.5, lỗi khi > 1 | Đạt | 6 | chân trái; 8.1 cm/s; khung đặt/nhấc 0.36; trôi mỗi pha 0.38 cm; đế lún 0.01 cm |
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
| AS_IdleToWalk | 99 | 96 | 102 | 116 | 118 | 66 | 633 | 108 | 126 | 139 | 348 | 133 |
| AS_Run | 365 (nguồn 332) | 390 (nguồn 356) | 383 (nguồn 353) | 550 (nguồn 525) | 129 (nguồn 646) | 521 (nguồn 612) | 650 (nguồn 689) | 430 (nguồn 418) | 349 (nguồn 429) | 500 (nguồn 497) | 499 (nguồn 620) | 138 |
| AS_Slash | 170 (nguồn 194) | 181 (nguồn 185) | 349 (nguồn 259) | 1131 (nguồn 1873) | 2220 (nguồn 2054) | 87 (nguồn 107) | 987 (nguồn 1481) | 684 (nguồn 1006) | 1396 (nguồn 1743) | 195 (nguồn 178) | 604 (nguồn 712) | 10097 |
| AS_Walk | 150 (nguồn 151) | 142 (nguồn 147) | 146 (nguồn 142) | 178 (nguồn 165) | 42 (nguồn 170) | 353 (nguồn 342) | 483 (nguồn 503) | 207 (nguồn 217) | 139 (nguồn 197) | 514 (nguồn 423) | 446 (nguồn 316) | 53 |
| AS_WalkToIdle | 99 (nguồn 170) | 140 (nguồn 156) | 169 (nguồn 144) | 192 (nguồn 236) | 180 (nguồn 210) | 179 (nguồn 61) | 291 (nguồn 543) | 142 (nguồn 172) | 183 (nguồn 170) | 158 (nguồn 133) | 260 (nguồn 238) | 209 |

## Chạy lại

```
python anims/kiem/script/a10_qa_chay.py --clip <thư mục clip> --ra <thư mục kết quả> [--moc ketqua.json cũ] [--tu_kiem]
```
Đầu vào (sha256, 12 ký tự): SK b61fd6beaeb6, v3 191767caa4cd, kiem 9e883ff56346, toc 3fe23aa6d027. Thời gian chạy 78 s.
