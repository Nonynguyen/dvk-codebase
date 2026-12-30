# A07 / 02 / 2026-12-23

- Trạng thái: mới xong phần đo trong UE. Còn thiếu ảnh có thước.
- Thực hiện: agent môi trường UE. Không sửa status.json, không đánh PASS.
- Đầu vào: map `/Game/DVK/V2/Maps/LV_DaoVongKiem_V2` lưu lúc 22:41 ngày 23-12-2026. UE 5.9 chạy bản editor `-game`, RTX 3080. Bản khối thô còn nguyên ở `/Game/DVK`.
- Script: `pipeline/ue_final` (b3 nhập lưới, b5 dựng map, b6 kiểm sau, trong_game.py chụp ảnh).

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Kích thước SM_KiemVong trong UE | 156 cm ở scale 1 (theo concept, thay mức 100 cm của phiếu) | 28,3 x 5,8 x 156,0 cm | Đạt | pipeline/ue_final/ket_qua/b3_luoi.json |
| LOD | 3 mức | 6846 / 1772 / 434 tam giác | Đạt | như trên |
| Texture kiếm | 2048, đúng kiểu nén và sRGB | đúng cả 3 | Đạt | pipeline/ue_final/ket_qua/b6_kiem_sau.json |
| Ảnh cận tay cầm kiếm, thước 156 cm, ánh sáng trung tính | có ảnh | chưa chụp | Chưa thử | |
| Lưỡi trong UE nâu tối hơn Blender | xác định nguyên nhân | xem dưới | Chưa kết luận | |

## Lưỡi kiếm nâu tối

- Texture không nâu: màu nền trung bình vùng kim loại là (137, 131, 127), gần xám trung tính; metallic khoảng 0,98; nhám khoảng 0,41. MI_Sword không nhân thêm màu.
- Kim loại gần như chỉ hiện màu phản chiếu, mà quanh nhân vật là đất nâu, cỏ úa và bóng cây. Đây là giả thuyết hợp lý nhất, chưa kiểm bằng ảnh.
- Cách kiểm: chụp cùng góc với trời xám trung tính, tắt sương và chỉnh màu. Lưỡi hết nâu thì nguyên nhân là môi trường, không phải vật liệu.

## Bước kế

Chạy `ue_canh.sh chup ket_qua/kh_kiem.json`. Bốn ảnh ra ở A07/01/ue_v2. Thước chỉ sinh trong lượt chụp, không lưu vào map.
