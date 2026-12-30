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
