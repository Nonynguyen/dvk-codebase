# A17 / 02 / 2026-12-23

- Trạng thái: đã thử trong UE. Chờ duyệt; A03 và A16 chưa PASS.
- Thực hiện: agent môi trường UE. Không sửa status.json, không đánh PASS.
- Đầu vào: map `/Game/DVK/V2/Maps/LV_DaoVongKiem_V2` lưu lúc 22:41 ngày 23-12-2026. UE 5.9 chạy bản editor `-game`, RTX 3080. Bản khối thô còn nguyên ở `/Game/DVK`.
- Script: `pipeline/ue_final` (b3 nhập lưới, b5 dựng map, b6 kiểm sau, trong_game.py chụp ảnh).

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Nhập 17 lưới, đặt 276 vật | đủ | đủ, 172 vật có va chạm | Đạt | pipeline/ue_final/ket_qua/b6_kiem_sau.json, b5_canh.json |
| Vào sân tới P18 rồi quay ra | không vướng | kẹt 0 ở P16-P17-P18, cả đi lẫn về | Đạt, thử ở tốc độ nhanh 6 lần | A21/01/route/route_test.csv |
| Hai tháp lệch và cổng đọc được từ P10 | có | thấy cả ba | Đạt bằng mắt | A16/01/ue_v2/va_cham_P10.png, A21/01/lan2/P10.png |
| Lỗ nhỏ thấy trời cạnh tháp trái ở P14 | xác định nguyên nhân | là khe vỡ chữ V giữa thành tháp gãy và đầu tường nam, nhìn chéo từ P14 thì thu lại thành lỗ | Thuộc phần sập, không phải hở mối ghép | A17/01/ue_v2/P14_noi_thap_trai.png, thap_trai_gan.png |
| Khe xuyên trời giữa tường và trụ | không có | không thấy trong các ảnh đã xem | Đạt bằng mắt; phép đo tia nằm ở lần 01 | như trên |

## Vấn đề còn lại

- Vài viên đá đổ gần chân tháp có vân lồi lõm phóng to, thấy rõ khi đứng dưới khoảng 10 m (thap_trai_gan.png). Không ảnh hưởng ở góc chơi thường.
- Chưa thử camera áp sát vòm cổng và chân tường.

## Bước kế

Chủ dự án xác nhận chấp nhận khe vỡ ở P14.
