# A11 / 01 / 2026-12-23
- Trạng thái: ACTIVE. Giáp trên, giáp dưới, vải, bạc xong. Kiếm chờ A07. Làm luôn phần màu của A12 cho 4 bộ này.
- Đầu vào: Knight_paint_low.fbx, map bake có sẵn (4096). Painter 9.1.1. Tệp: models/nhan-vat/painter/Knight.spp, 41 lớp có tên.
- Xuất: models/nhan-vat/textures/Knight/T_<Set>_BC, _N (DirectX), _ORM, 2048.

| Phép thử | Mong đợi | Thực tế | Kết quả | Bằng chứng |
|---|---|---|---|---|
| Map đầu vào | đủ 6 loại cho 4 bộ | 24/24 gắn được | Đạt | bake_log.csv |
| Lớp và mask | 41/41 | 41/41, script tự đếm lại | Đạt | Knight.spp |
| Hướng đường nổi | nổi ra ngoài | hoa văn vàng, ren nổi đúng chiều khi render với quy ước DirectX | Đạt bằng mắt | lan4_het_xuyen.png |
| Mảng đen, bóng lạ | không | không thấy ở 6 góc | Đạt bằng mắt | lan4_het_xuyen.png |
| So concept | thép xanh tím, vàng cổ, voan xanh sang tím | chủ dự án duyệt chất liệu giáp ngày 2026-12-23, trên bản 5 | Đạt | concept_1.png, concept_2.png |

## Khác concept
- Đã sửa ở lần 5: cổ áo nền ánh vàng, vảy hông bạc tương phản (lan5_co_ao_vay_hong.png).
- Voan đang đục, chưa có độ xuyên sáng; cần làm ở vật liệu UE.
## Vấn đề còn lại
- Normal vải có vài vệt lỗi nhỏ từ bản bake gốc (vệt ngắn trên váy).
- Chưa xem trong UE.
