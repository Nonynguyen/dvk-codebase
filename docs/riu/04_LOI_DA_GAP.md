# Lỗi đã gặp ở dự án này

Bài học chung nằm ở kho `knowledge-base`. Đây chỉ là chuyện riêng của cây rìu.

| Dấu hiệu | Nguyên nhân | Đã xử lý |
|---|---|---|
| Texture sai hẳn so với UV | Xuất khi bake còn chạy | Chờ bake xong, ghép lại mask, xuất đè |
| Normal cũ quay lại ở cánh và tam thoi | `riu_05_mask.py` đọc mọi `bake_n*.npz`, tệp sau đè tệp trước | Tệp sửa phải đứng sau theo tên (`n3b` sau `n3`); kiểm thứ tự khi thêm tệp |
| UV không khớp bake sau khi sửa lưới | Đóng gói lại làm đảo đổi chỗ | Khóa bố cục trong `uv_khoa.json` |
| Mặt phẳng ở cánh bướm ám bóng | Pháp tuyến bị kéo cong ở mép | Pháp tuyến theo diện tích, ép phẳng ở giữa, bake lại normal |
| Mép hoa văn răng cưa | Phép affine của Pillow | Tự nội suy song tuyến |
| Lưỡi trông như vân gỗ | Lớp loang quá đậm, ngả nâu | Đổi màu ở lượt sơn 3 |
| Chọn mask trong Painter lúc được lúc không | Hộp chọn mở chậm | Thử lại tối đa 4 lần, xác nhận bằng `hasMask` |
| `RIU_quad` "biến mất" | Đang ẩn có chủ ý, vì trùng khít với `SM_RiuVong` | Bật lại trong Outliner, ẩn bản kia |
| `Riu.spp` báo chưa lưu dù không ai sửa | Chưa rõ | Sao lưu rồi mới lưu; xem mục "Chưa kiểm" ở 03 |
| Tóc lệch khỏi đầu trong cảnh xem thử | Lấy tóc từ tệp khác tỉ lệ | Lấy `Toc` từ `Knight_Full.blend`, thu 0,01 |
| Da lòi qua váy khi khuỵu | Thân dưới vẫn hiện | Ẩn khoảng 500 mặt da bị che, chỉ trong cảnh xem thử |
| Công cụ Blender MCP không thấy | Blender chưa bật addon | Mở Blender, bật addon, cổng 9876 |

## Lịch sử các bản đòn vung
| Bản | Vì sao làm lại |
|---|---|
| 1 | Chưa có lực, tay xuyên người 16 khung |
| 2 | Rìu vặn ngược ở nhát đầu, tầm ngắn |
| 3 | Nhát quét quá thấp, tay chưa thẳng |
| 4 | Hai tay vắt chéo sau cú quét |
| 5 | Bàn tay phải vặn cuối cú quét |
| 6 | **Được duyệt** |
| 7 | Thêm vải bay, chờ duyệt |
