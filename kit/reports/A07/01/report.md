# A07 / 01 / 2026-12-23

- Trạng thái: ACTIVE. Agent kiếm dựng, phiên chính rà soát và chỉnh màu nền chắn tay.
- Đầu vào: concept trong 01_REF/01_CONCEPT, bản mock v2. Công cụ: Blender 5.2.2, numpy.
- Đầu ra: models/kiem/blender/Sword.blend, models/kiem/fbx/Sword/SM_KiemVong{,_LOD1,_LOD2}.fbx, models/kiem/textures/Sword/T_Sword_{BC,N,ORM}.png. Dựng lại bằng a07_01 đến a07_06.
- Phiếu ghi dài 100 ± 1 cm. Bản này dài 156 cm theo concept, chủ dự án yêu cầu làm đúng concept (KNIGHT_ART_SPEC.md).

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Kích thước sau khi nhập lại FBX | 156 cm, gốc ở điểm nắm | z −28,6 đến +127,4 cm, chắn tay 28,3 cm | Đạt (Blender) | check.json |
| Lưới | LOD0 dưới 10.000 | 6846 / 1772 / 434 tam giác | Đạt | check.json, lod_0_1_2.png |
| Normal | DirectX | lệch 2–11 độ khi đọc DirectX, 7–33 độ khi đọc OpenGL | Đạt | check.json |
| Giống concept | cùng dáng và màu | chắn tay ban đầu nền quá tối, đã chỉnh ở bản 2 | Đã duyệt hình thức, 23-12-2026 | sosanh_full.png, sosanh_hilt.png, sosanh_hilt_v2.png |
| Nắm trong tay có xương | cán không rời lòng bàn tay | chưa thử với bộ xương cuối | Chưa kiểm | |
| Tỷ lệ trong UE | 156 cm ở scale 1 | chưa chạy UE | Chưa kiểm | |

## Vấn đề còn lại
Ký tự, hoa văn khối giữa, đuôi kiếm và mặt sau là phần tự sáng tác vì ảnh concept không đọc được. LOD2 chỉ dùng ở xa. Nửa lưỡi phía mũi khoảng 25 px/cm.

## Bước kế
Thử tay cầm khi A09 xong, thử UE khi chủ dự án cho chạy lại. A07 còn phụ thuộc A03.

## Duyệt

Chủ dự án duyệt trong phiên 23-12-2026: hình thức kiếm. Phần kiểm trong UE chưa làm.
