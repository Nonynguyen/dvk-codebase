# A04 / 01 / 2026-12-23

- Trạng thái đề xuất: PASS, chờ chủ phiên duyệt. Lập khi rà soát, từ nhật ký chạy đã có. Không chạy lại UE.
- Bản đầu vào: map `/Game/DVK/Maps/LV_DaoVongKiem` (bản khối thô, UE 5.9). Mốc theo `../../../reference/route.csv`.
- Giới hạn: đo trên bản khối thô, lượt về chạy 420 cm/s. Tốc độ chạy đã đổi thành 320. Bản đồ hoàn thiện `LV_DaoVongKiem_V2` đã đi lại hai chiều ở 180 và 320 lúc 21:56, cũng 0 kẹt, 0 rơi: `../../A21/01/route/test_log.txt`.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Bắt đầu đúng bờ | P01 (-16200, -16800) | nhân vật ở (-16200, -16800) | Đạt | test_log.txt dòng 1 |
| Đi P01 đến P18 | tới sân cổng | 200,8 s, 360,9 m ở 180 cm/s | Đạt | route_test.csv |
| Chạy P18 về P01 | về được bờ | 86,1 s, đồng hồ dừng ở 286,9 s, tổng 721,8 m | Đạt | route_test.csv |
| Kẹt, rơi, dịch chuyển cưỡng bức | 0 | 0, 0, 0 | Đạt | test_log.txt dòng TONG |
| Cao độ chân so với mốc | không ghi trong thẻ | -6 đến +9 cm | Ghi nhận | route_asbuilt.csv |
| Vị trí ghi nhận so với mốc | không ghi trong thẻ | tối đa 120 cm (máy thử tính là đã tới khi vào gần mốc) | Ghi nhận | route_asbuilt.csv |
| Thời gian đi bộ có dừng ngắm | nhắm 3 đến 5 phút | 3 phút 21 giây khi không dừng | Đạt, sát mức dưới | route_test.csv |
| Thấy tháp từ xa | thấy từ bờ | P01 thấy tháp mờ ở xa, P10 thấy hai tháp và cổng | Đạt bằng mắt | P01.png, P10.png |
| Năm ảnh mốc 1 đến 5 | đủ | P01, P06, P10, P14, P18 | Đạt | P01.png đến P18.png |

## Vấn đề còn lại

Lượt đi không dừng ngắm nên chưa có số đo thời gian có dừng. Không có video, dùng nhật ký có thời gian như thẻ cho phép.

## Bước kế

A16: chụp ảnh va chạm và khe nhìn ra biển trên `LV_DaoVongKiem_V2`.
