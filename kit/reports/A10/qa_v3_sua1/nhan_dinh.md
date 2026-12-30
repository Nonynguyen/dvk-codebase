## Nhận định của người kiểm (dot1, SUA 1)

### AS_Slash: Đạt có cảnh báo

Lỗi bật ngược đã hết. Không còn việc bắt buộc phải sửa. Ba dòng "Lỗi" của AS_Slash ở bảng máy đều là khác nguồn có chủ ý (hai đầu clip về thế AS_Idle, lấy đà thấp).

| Mũi kiếm lúc quay về | Bản trước, khung 21 | SUA 1, khung 25 |
|---|---|---|
| Đổi hướng trong một khung | 162° | 86° |
| Tốc độ trước và sau | 31,4 và 19,8 cm/khung | 15,5 và 20,9 cm/khung |
| Đổi vận tốc | 50,6 cm/khung | 25,1 cm/khung |
| Độ nhảy so với mức tự nhiên | Lỗi | cả clip cao nhất 1,08 lần, Đạt |

(Người làm gọi chỗ này là khung 26; tôi đánh số theo khung nằm giữa hai đoạn chuyển động.)

**Mắt có thấy giật không?** Theo tôi là không, ở cả 30 và 60 fps. Kiếm chậm dần từ khung 20 (31, 23, 19, 14 cm/khung) rồi lượn vòng chứ không quay ngược trên cùng đường. Chuỗi ảnh nửa khung một từ 20 đến 30 cho thấy lưỡi đi qua phương thẳng đứng rồi ngả về đều. UE nội suy giữa các khóa 30 fps nên ở 60 fps góc gãy vẫn là một góc đó, không tệ hơn. Chỗ còn hơi gấp: khuỷu phải (lowerarm_r) từ 3,5 lên 16,3°/khung ở khung 24 sang 25; làm mềm thêm là tùy chọn. Đây là phán đoán từ ảnh tĩnh và số đo, chưa phải xem chuyển động trong UE.

**Đoạn lấy đà** (khung 7 đến 10) nhanh hơn bản trước: mũi kiếm tới 71 cm/khung, đổi vận tốc 47 cm/khung ở khung 9. Kiếm ảo gắn vào clip nguồn cũng đổi 46 cm/khung ở khung 10, nên coi là tự nhiên.

### Cẳng tay phải

| | Bản trước | SUA 1 |
|---|---|---|
| Vặn nhanh nhất, khuỷu tới cổ tay | 36°/khung (khung 1 sang 2) | 28°/khung (khung 2 sang 3) |
| Xoắn tổng lớn nhất | 90° | 98,8° ở khung 7 |

**Giáp trên lưới Thu_v2 không bị thắt.** Bán kính giáp cẳng tay ở khung 7 bằng 1,00 lần lúc nghỉ tại mọi lát từ khuỷu tới cổ tay, vì rig cho cả ống giáp xoay cứng theo `lowerarm_twist_01_r`. Phần xoắn dồn về vùng khuỷu và bắp tay: cạnh lưới ở đó co còn 0,81 và giãn tới 1,16 lần, gần bằng bản trước (0,82 và 1,16). Ảnh `cang_tay_luoi_Thu_v2.png` không thấy bóp hay rách. Giá trị 98,8° sát ngưỡng 100 của tôi, nhưng ngưỡng đó đặt cho lưới không có xương xoắn.

Clip dot1 chỉ có 74 xương nên tôi dựng ba xương xoắn theo luật rig; áp thử cho bản trước thì trùng bản 142 xương đã xuất (lệch dưới 0,001 cm). Bản 142 xương của SUA 1 chưa có để đo trực tiếp.

### Ngón trỏ, cả 6 clip: Đạt

Đốt giữa cách cán 0,1 cm (trước 2,1), đầu ngón 0,2 cm (trước 0,6). Tay lún vào kiếm 0,06 cm. Kiếm không cắt gì, thấp nhất 6,5 cm trên sàn (Slash khung 7). Bốn clip Idle, Walk, Run, IdleToWalk không đổi gì ngoài ngón trỏ (lệch 0,0 cm). AS_WalkToIdle: mũi giày quệt sàn từ 4,2 còn 0,9 cm, Đạt.

### Phản biện về ánh xạ thời gian: người làm đúng

Tôi viết phép tự căn chỉ dùng hông, ngực, đầu và chân, không dùng tay và không dùng số người làm khai. Kết quả độc lập: khung 14 ứng khung nguồn 49,0 và khung 20 ứng 60,9, đúng như họ nói.

| Bản SUA 1, khung 12 đến 20 | Ánh xạ đều (sai) | Tự căn |
|---|---|---|
| Thân lệch nguồn (khung 9 đến 22) | 10,7° | 0,1° |
| Bắp tay phải | 26 đến 85° | 3 đến 15° (3° ở khung chém) |
| Cẳng tay phải | 17 đến 49° | 10 đến 19° |
| Tay trái, trung vị cả clip | 30° | 12,8° (Đạt) |

Bản trước đo lại: bắp tay 5 đến 16°, không phải 16 đến 38° như tôi báo. Tức câu "8 đến 18°" ban đầu của người làm gần đúng, họ không cần rút lại. Đã sửa trong `../qa_v3/report.md`. Từ khoảng khung 27 clip đã trộn về AS_Idle nên khung nguồn tương ứng không còn xác định chắc; số ở đoạn đó chỉ để tham khảo.

### Kết luận từng clip

| Clip | Kết luận |
|---|---|
| AS_Idle, AS_Walk, AS_Run, AS_WalkToIdle | Đạt có cảnh báo (tay kiếm khác nguồn có chủ ý; Run hông nhấp nhô ít hơn nguồn khoảng 1/3) |
| AS_IdleToWalk | Đạt |
| AS_Slash | Đạt có cảnh báo |

### Chưa kiểm

Chưa chạy trong UE. Váy, khăn, xích chờ bản 142 xương của SUA 1.
