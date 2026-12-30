# A14 / 01 / 2026-12-23

- Trạng thái: PASS. Người điều phối viết mã và chạy thử.
- Môi trường: UE 5.9, `-game`, map `LV_DaoVongKiem_V2`.
- Khác phiếu: C++ thay Blueprint, ánh xạ tên ở `anh_xa_ten.csv`. Chủ dự án chọn chạy 320 cm/s thay 420. Thêm tay cầm Xbox, nhảy, chém mạnh, chống kiếm theo yêu cầu.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Số nhân vật nhận điều khiển | 1 | 1 (`DVKKnight_0`) | Đạt | `dieu_khien.log` |
| W theo camera | đúng hướng sau khi xoay 90 độ | camera 30 độ đi 30,0; camera 120 độ đi 120,0 | Đạt | `../../A15/03/ue.log` |
| Shift | nhả ra thì đi bộ | giữ 320, nhả 180 cm/s | Đạt | `../../A15/03/ue.log` |
| Chuột | xoay camera | yaw 210,0 thành 217,8 | Đạt | `../../A15/03/ue.log` |
| Camera ở gốc cây | co rồi trở về êm | hai gốc cây (gần P06, P09): co tới 79 và 62 cm, về đủ 303 cm; dãn nhanh nhất 27,5 và 30,2 cm mỗi khung ở 30 khung/giây (trước khi sửa: 205) | Đạt | `goc_cay.mp4`, `goc_cay.log`, `../../A15/04_cay/` |
| Clip thử đầu vào | có | 37 giây: đi, xoay, chạy, combo, chém mạnh, nhảy, chống kiếm | Đạt bằng mắt | `dieu_khien.mp4` |
| Esc | thoát | thoát được ở `-game`; bản đóng gói thử lại ở A23 | Một phần | `dieu_khien.log` |

## Vấn đề còn lại

- Trước khi sửa, camera bật 205 cm trong một khung khi ra khỏi thân cây. Đã thay bằng `UDVKSpringArm`: co ngay, dãn dần.
- Nhảy khi đang chạy từng làm chân chìm 11 cm; đã đổi cách trộn, agent nhân vật đo lại.
- Tay cầm mới kiểm qua ánh xạ phím, chưa có người thử lại sau bản này.
