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

