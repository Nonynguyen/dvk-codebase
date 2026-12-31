# Hợp đồng bố cục lâu đài

Chủ dự án duyệt ngày 31-12-2026. Mọi vị trí nằm trong `pipeline/lau-dai/bo_cuc.py`; đổi thì sửa ở đó rồi chạy `python pipeline/lau-dai/bo_cuc.py ghi`. Kế hoạch có hình: [ke_hoach_lau_dai.html](ke_hoach_lau_dai.html).

## Sáu lựa chọn đã chốt

| Câu hỏi | Chọn |
|---|---|
| Trận đánh xảy ra khi nào | Năm 1016, vài ngày trước khi người chơi tới |
| Lâu đài cao cỡ nào | Tháp chính năm tầng, hai cánh hai đến ba tầng |
| "Xe pháo" | Máy bắn đá, nỏ lớn, xe húc, xe kéo |
| Mức máu me | Vừa: máu khô, vết đâm, che mặt |
| Vào được mấy tầng | Cả năm tầng và sân thượng |
| Thân người | Cài MPFB vào Blender (MakeHuman, người xuất ra theo CC0) |

## Yêu cầu thêm

- Cửa chính mở thẳng vào phòng ngai, thảm đỏ từ cửa tới chân ngai, giữa thảm trống 3 m.
- Ngai gỗ sồi chạm khắc theo ảnh chủ dự án gửi chiều 31-12-2026 (thay kiểu ngai đá của Doom): lưng rất cao, nệm da đỏ, đỉnh và tay ngai chạm khắc, trên chín bậc đá khắc rune, kính xanh lục phía sau. Hoa văn tự vẽ, không chép ảnh.
- Nhà vua râu tóc bạc, áo choàng cổ lông, vương miện vàng, áo dài đai chạm, chết trên ngai, kiếm Viking xuyên ngực. Trần thủng ngay phía trên, ánh sáng rọi xuống ngai.
- Trong sảnh: đổ nát, cột gãy, vũ khí, dụng cụ, mười lá cờ đã qua trận đánh.
- Mặt trước bị máy bắn đá phá nát, nhiều mảnh vỡ ngoài sân.
- Chiến trường: xác người, mũ, khiên, tên, máy công thành; xác treo trên cây.

## Hệ tọa độ

`u` về đông, `v` về bắc tính từ mặt trước, `y` cao từ sàn tầng 1, đơn vị mét. Sang Unreal: X = v − 1, Y = u, Z = y + 12,15. Mọi lưới vỏ lâu đài dùng chung một gốc.

## Giới hạn

| Hạng mục | Mức |
|---|---|
| Nền | 44 × 28 m, nằm gọn trong tường thành cũ; gỡ 20 vật cũ ở giữa sân |
| Tầng | cao 4,8 m; sân thượng 24 m |
| Tường | ngoài 1,4 m, trong 0,8 m |
| Cửa | rộng từ 1,6 m, cao từ 2,6 m |
| Cầu thang | dốc dưới 40 độ |
| Tốc độ | dưới 14,5 ms mỗi khung ở 1080p, RTX 3080 |
| Mỗi lưới | dưới 80.000 tam giác |
