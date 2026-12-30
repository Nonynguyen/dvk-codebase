# Cấu hình máy và bản đo A24 (mẫu, chưa đo)

| Mục | Giá trị |
|---|---|
| CPU | Intel Core i5-14400F, 10 nhân, 16 luồng (máy đang làm việc) |
| GPU | NVIDIA GeForce RTX 3080 10 GB, driver 617.42 |
| RAM | 31,8 GB |
| Hệ điều hành | Windows 11 Pro |
| Màn hình | 2560 x 1440, 184 Hz |
| Engine | UE 5.9.0, changelist 61469031 |
| Máy đích | chưa có xác nhận của chủ dự án |
| Mã bản đóng gói | chưa có |
| Độ phân giải đo, render nội bộ | cần 1920 x 1080; tỷ lệ nội bộ chưa ghi |
| Mức chất lượng, giới hạn FPS, VSync, tạo khung hình | chưa ghi |

## Cách điền

1. Mỗi điểm một tệp: `P06_frame_times.csv`, `P14_frame_times.csv`, `P18_frame_times.csv`. Một dòng là một khung hình, cột `frame_ms`, dấu chấm thập phân. Các tệp trong thư mục này mới có dòng tiêu đề.
2. Chờ 10 giây cho tải ổn, ghi ít nhất 30 giây mỗi điểm. Giữ cả tệp gốc.
3. Chạy `python tools/frame_stats.py <tệp>`. Đạt khi trung bình từ 60 FPS và P95 không quá 16,7 ms.

`DVKTestDriver.cpp` hiện chỉ in số tổng dọc tuyến, chưa ghi từng khung ra CSV và chưa đo riêng ba điểm.
