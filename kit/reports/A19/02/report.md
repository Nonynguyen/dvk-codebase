# A19 / 02 / 2026-12-23

- Trạng thái: đã đặt trong UE. Chưa có ảnh toàn đồng dùng để đếm được.
- Thực hiện: agent môi trường UE. Không sửa status.json, không đánh PASS.
- Đầu vào: map `/Game/DVK/V2/Maps/LV_DaoVongKiem_V2` lưu lúc 22:41 ngày 23-12-2026. UE 5.9 chạy bản editor `-game`, RTX 3080. Bản khối thô còn nguyên ở `/Game/DVK`.
- Script: `pipeline/ue_final` (b3 nhập lưới, b5 dựng map, b6 kiểm sau, trong_game.py chụp ảnh).

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Số món trong map | 65 | 65: 58 vũ khí, 7 cọc | Đạt | pipeline/ue_final/ket_qua/b6_kiem_sau.json |
| Tuyến không bị chặn | không kẹt | kẹt 0; mọi món tắt va chạm | Đạt | A21/01/route/test_log.txt |
| Vùng trống quanh P14 | đường kính 12 m | món gần nhất cách 7,0 m | Đạt | models/moi-truong/bo-tri/placements_weapons.json |
| Phân biệt vũ khí gỉ với kiếm đang cầm | rõ | kiếm bỏ lại nâu đỏ, sần; kiếm đang cầm xám thép | Đạt bằng mắt | A19/01/ue_v2/so_kiem_gi_va_kiem_cam.png |
| 40-70 vũ khí nhìn thấy | đếm trên ảnh UE | chưa đếm được: ba ảnh đã chụp lệch hướng, mỗi ảnh chỉ thấy vài món | Chưa đạt bằng chứng | A19/01/ue_v2/P14_toan_dong_1.png đến _3.png |

## Vấn đề còn lại

- Từ P14 mỗi hướng nhìn chỉ có tối đa 16 món trong bán kính 40 m, theo tọa độ đặt; từ P13 là 23 món. Một ảnh từ tầm mắt không thể đủ 40 món. Phép đếm 42-48 ở lần 01 là tính dọc cả đoạn P10 đến P18.
- Cỏ cao che bớt lưỡi kiếm ở xa.

## Bước kế

Chụp lại từ P14 (hai hướng nhiều món nhất), P13 và một ảnh trên cao, rồi đếm. Chủ dự án xác nhận cách đếm: trong một ảnh, hay dọc tuyến.
