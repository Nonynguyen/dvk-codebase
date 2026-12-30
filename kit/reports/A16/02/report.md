# A16 / 02 / 2026-12-23

- Trạng thái: đã thử trong UE, đủ các ảnh phiếu yêu cầu. Chờ duyệt.
- Thực hiện: agent môi trường UE. Không sửa status.json, không đánh PASS.
- Đầu vào: map `/Game/DVK/V2/Maps/LV_DaoVongKiem_V2` lưu lúc 22:41 ngày 23-12-2026. UE 5.9 chạy bản editor `-game`, RTX 3080. Bản khối thô còn nguyên ở `/Game/DVK`.
- Script: `pipeline/ue_final` (b3 nhập lưới, b5 dựng map, b6 kiểm sau, trong_game.py chụp ảnh).

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Đi P01 đến P18 rồi chạy về | không kẹt, không rơi | 731,8 m; kẹt 0, rơi 0, dịch chuyển cưỡng bức 0 | Đạt, xem giới hạn 1 | A21/01/route/test_log.txt |
| Chân so với cao độ route.csv | bám đất | -4 đến +7 cm ở 34 lượt mốc | Đạt | A21/01/route/route_test.csv |
| P01 không dưới nước | cao hơn 0 | chân thấp nhất 202 cm | Đạt | như trên |
| Vật đảo hở chân trên 10 cm | 0 | 0 trên 1.517 vật đảo và 25.938 cụm cỏ | Đạt | A21/01/route/test_log.txt |
| Hiển thị va chạm P01, P10, P18 | lưới va chạm bám mặt đất | bám mặt đất ở cả ba ảnh | Đạt bằng mắt | A16/01/ue_v2/va_cham_P01.png, va_cham_P10.png, va_cham_P18.png |
| Thấy biển tại bờ | có | thấy rõ mặt nước và chân trời | Đạt bằng mắt | A16/01/ue_v2/P01_bien.png |
| Thấy biển qua một khe cây | có | P04, hướng 237 độ, biển bên trái cây | Đạt bằng mắt | A16/01/ue_v2/P04_khe_cay_bien.png |
| Tường chặn ra biển | không lọt | 160 đoạn đã đặt, đoạn gần P01 nhất cách 13,8 m | Chưa thử đâm vào tường trên map V2 | pipeline/ue_final/ket_qua/b5_canh.log |

## Giới hạn và vấn đề còn lại

1. Lượt đi chạy với thời gian nhanh 6 lần, lúc GPU bị tiến trình khác chiếm nên bước mô phỏng dài. Cần một lượt tốc độ thật.
2. Trong ảnh khe cây, nhân vật đang ở giữa một động tác, nhiều khả năng do tay cầm lọt vào lượt chụp nền. Ảnh vẫn dùng được cho việc thấy biển, sẽ chụp lại.

## Bước kế

Chạy route tốc độ thật và chế độ `walls` trên map V2.
