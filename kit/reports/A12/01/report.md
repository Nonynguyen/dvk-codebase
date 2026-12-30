# A12 / 01 / 2026-12-23

- Trạng thái: chưa mở phiếu chính thức (cần A10, A11). Đây là phần da, mặt, mắt làm trước trong Blender.
- Đầu vào: Body_under.blend (body_low1_fix), map bake sẵn của chủ dự án (chỉ đọc), concept 000758, 205921, 205939.
- Đầu ra: models/nhan-vat/textures/Skin/T_{Head,Body}_{BC,N,ORM}.png 4096, T_Eye_* 1024, T_Skin_SSS 2048, models/nhan-vat/blender/Knight_Eyelash.blend. Chỉnh lại qua models/nhan-vat/nguon/Skin/skin_params.json.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Normal theo lưới thân mới | lệch dưới 1 độ | 0,02 độ (agent đo) | Đạt | 11_kenh_xanh_directx.png |
| Lông mi | chân mi sát da | cách trung bình 0,12 mm, tối đa 0,19 mm (agent đo) | Đạt | 06_can_mat_cycles_eevee.png |
| Đường nối cổ | không thấy vệt | tối đa 3/255 trước bước khử cuối (agent đo) | Đạt bằng mắt | 07_co_lung_tay.png |
| Giống concept | hai nốt ruồi, môi, mắt, phấn mắt | có đủ; môi rộng và mắt mở to hơn do hình khối | Đã duyệt hình thức, 23-12-2026 | 05_so_concept_cuoi.png |
| Ghép đủ bộ | da không lòi qua giáp ở dáng đứng | không thấy ở bốn góc | Đạt bằng mắt | 12_ghep_du_bo.png |
| Đối chiếu trong UE | cùng màu với Blender | chưa chạy UE | Chưa kiểm | |

## Vấn đề còn lại
Vết sẹo lưng có sẵn trong bản high, đang giữ, chờ chủ dự án quyết định.

## Bước kế
Ghép vào SK_NuHiepSi khi A09 xong.

## Duyệt

Chủ dự án duyệt trong phiên 23-12-2026: da và mặt; giữ vết sẹo trên lưng. Phần kiểm trong UE chưa làm.
