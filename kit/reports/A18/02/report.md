# A18 / 02 / 2026-12-23

- Trạng thái: đã nhập và đo trong UE. Còn thiếu xem đổi LOD khi chạy và quyết định về va chạm rễ.
- Thực hiện: agent môi trường UE. Không sửa status.json, không đánh PASS.
- Đầu vào: map `/Game/DVK/V2/Maps/LV_DaoVongKiem_V2` lưu lúc 22:41 ngày 23-12-2026. UE 5.9 chạy bản editor `-game`, RTX 3080. Bản khối thô còn nguyên ở `/Game/DVK`.
- Script: `pipeline/ue_final` (b3 nhập lưới, b5 dựng map, b6 kiểm sau, trong_game.py chụp ảnh).

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Cây lơ lửng | không có | 515 cây chính và 638 cây nền, không gốc nào cao hơn mặt đất | Đạt | A21/01/route/test_log.txt |
| Cỏ chặn nhân vật | không | cả 25.938 cụm tắt va chạm | Đạt | models/moi-truong/bo-tri/placements_grass.json |
| Texture lá, cỏ sau khi giữ độ phủ alpha | đúng cỡ nguồn | T_Leaves, T_Grass 2048; T_LeavesBG, T_Ivy 1024. Số 32 báo trước đây là ảnh tạm lúc đang dựng | Đạt | pipeline/ue_final/ket_qua/b6_kiem_sau.json |
| Khung hình P06, 1920x1080, Epic, GPU rảnh | từ 60 FPS | trung bình 14,3-15,6 ms; p95 16,1-18,4 ms | Sát ngưỡng, p95 có lúc vượt 16,7 ms | A18/02/khung_hinh_P06_P14_1080p.json, các dòng nen1-nen3 |
| Khung hình P14, cùng cấu hình | từ 60 FPS | trung bình 11,0-12,0 ms; p95 12,7-14,3 ms | Đạt khi đứng yên | như trên |
| Ảnh ngược sáng trong rừng (P06) | có | thân và tán đọc rõ, không thấy viền sáng quanh lá; nền trời bị cháy trắng do phơi sáng ở P06 | Đạt về lá; chụp lại sau khi sửa phơi sáng | A18/01/ue_v2/P06_nguoc_sang.png |
| Ảnh ngược sáng ở bìa rừng (P10) | có | ảnh đã chụp bị lệch hướng, nhìn về thành chứ không về phía nắng | Chưa đạt bằng chứng, phải chụp lại | A18/01/ue_v2/P10_nguoc_sang.png |
| Đổi LOD khi chạy | không nháy rõ | chưa xem | Chưa thử | |

## Vấn đề còn lại

- Bóng đổ là nhóm tách được nặng nhất ở P06, khoảng 5,5-6 ms. Bỏ vẽ lại bóng khi vật chuyển động giảm khoảng 4 ms, chủ yếu do cây đung đưa. Chưa đổi gì trong cảnh.
- Phiếu yêu cầu va chạm ở rễ lớn. Hiện 46 rễ đều tắt va chạm và FBX của rễ không có khối UCX, nên bật cờ thôi chưa đủ. Cần dựng thêm khối va chạm, hoặc chủ dự án chấp nhận rễ là vật trang trí.

## Bước kế

Quyết định về rễ, rồi quay một đoạn chạy qua rừng để xem đổi LOD.
