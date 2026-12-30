# A01 / 01 / 2026-12-23

- PASS, thực hiện bởi Claude Code
- Nguồn: E:\Model\Ghostblade fix new\04_HAIR\blender\hair test.blend (chỉ đọc). Gốc sản xuất: . UE: game/DaoVongKiem/DaoVongKiem.uproject (mới)
- Bản làm việc: models/nhan-vat/blender/Knight_v001.blend. Quay lại: sao lại từ nguồn

| Phép thử | Mong đợi | Thực tế | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| SHA-256 nguồn trước / sau | caa98201…e7392 | Trùng cả hai lần | Đạt | reference/source.json |
| Mesh / Curve / Armature | 130 / 199 / 0 | 130 / 199 / 0 | Đạt | audit.json |
| Tam giác Collection / 11 xích | 378.076 / 288.576 | Trùng | Đạt | audit.json |
| Ảnh | 15 chưa nhúng | 15 đọc được trên đĩa, 0 thiếu, 0 nhúng | Đạt | workcopy.json |
| Mở lại bản sao | Được, giữ đường dẫn | Được, 0 ảnh thiếu | Đạt | workcopy.json |
| UE 5.9 mở dự án | Được | 0 lỗi, 0 cảnh báo | Đạt | capabilities.md |

## Vấn đề còn lại
- Chưa chụp Outliner bằng ảnh vì chạy nền; danh sách collection từng đối tượng nằm trong audit.json.
- giap_canh_tay_02 nằm cạnh ống chân (z 0,44–0,60 m), mong_tay rộng khoảng 0,9 m và cách xa thân. Xử lý ở A05.
- UE: chưa thử chụp ảnh, biên dịch, đóng gói.

## Bước kế
A02.
