# A07 / 03 / 2026-12-23

- Trạng thái đề xuất: **PASS**, tính theo chiều dài 156 cm chủ dự án đã chọn. Người điều phối chốt; chưa sửa `status.json`. Agent Claude thực hiện.
- Đầu vào: map `LV_DaoVongKiem_V2`, `SM_KiemVong` gắn vào socket `Sword_R` trên nhân vật thật. UE 5.9, chạy `-game` không cửa sổ.
- Không sửa vật liệu, texture hay map. Thước và đèn trung tính chỉ sinh trong lượt chụp.
- Chạy lại: `pipeline/a07/chup.sh pipeline/a07/kh_1.json` (rồi `kh_2.json`), `pipeline/a07/do_mau.py`.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Chiều dài kiếm trong UE | 156 cm ở scale 1 (phiếu ghi 100, đã thay theo concept) | z từ -28,6 đến 127,4 cm, tức 156,0 cm | Đạt | `trung_tinh_thuoc_du.png`; `../02/report.md` |
| Ảnh có thước và tay | thước 156 cm, ánh sáng trung tính | thước 15 đoạn 10 cm và 1 đoạn 6 cm, song song với kiếm | Đạt | `trung_tinh_thuoc_du.png`, `trung_tinh_toan.png` |
| Tay cầm | cán nằm trong lòng bàn tay | các ngón ôm quanh cán, nhìn từ hai phía; tư thế đứng yên | Đạt bằng mắt | `trung_tinh_tay.png`, `trung_tinh_tay_duoi.png` |
| Mũi và cạnh chém | nhận ra được | mũi nhọn, sống giữa và hai cạnh rõ | Đạt bằng mắt | `trung_tinh_luoi.png`, `trung_tinh_toan.png` |
| Lưỡi trông nâu | tìm ra nguyên nhân | do phản chiếu mặt đất, không do vật liệu | Đạt | `do_mau_luoi.json`, `diem_do_mau.png` |

Trong ảnh, thước nằm gần máy hơn kiếm nên trông hơi dài hơn. Số đo chiều dài lấy từ hộp bao của lưới, không đo trên ảnh.

## Vì sao lưỡi trông nâu

| Trường hợp | RGB trên lưỡi | R trừ B |
|---|---|---|
| Texture, vùng thép | 122, 126, 142 | -21 |
| Map chính, đèn trung tính | 118, 120, 134 | -17 |
| Map chính, đèn game | 84, 92, 115 | -31 |
| Map thử, lưỡi dựng dọc | 38, 43, 60 | -22 |
| Map thử, lưỡi nằm ngang | 23, 23, 27 | -4 |
| Map chính, đèn trung tính, nhìn từ dưới lên | 39, 38, 42 | -3 |
| Concept, cạnh trái / cạnh phải | 91, 83, 87 / 102, 105, 112 | +5 / -10 |

- Hai dòng map thử dùng cùng kiếm, cùng đèn, chỉ khác hướng lưỡi. Hướng về trời thì lưỡi xanh thép; hướng xuống đất thì mất sắc xanh và tối đi. Lưỡi là kim loại gần như hoàn toàn nên lấy màu của thứ nó phản chiếu.
- Lưỡi chưa bao giờ nâu thật (R luôn thấp hơn B). Nó thành xám tối, đặt trên nền đất nâu và cạnh hoa văn vàng nên mắt thấy ngả nâu.
- Lần 02 ghi vùng kim loại là 137, 131, 127. Số đó gộp cả phần vàng; tách riêng thép thì ra xám xanh như trên.

**Quyết định: giữ nguyên vật liệu.** Màu thép gần concept, chỉ xanh hơn một chút dưới đèn game do ánh trời. Nâng màu nền để chống tối sẽ làm lưỡi quá sáng khi bắt nắng. Nếu muốn lưỡi sáng hơn lúc chém thì chỉnh đèn hoặc phản chiếu của cảnh.

## Vấn đề còn lại

- Tay cầm lúc chém chưa kiểm ở đây; A10 xác nhận trên các đòn đánh.
- Tệp nguồn là `models/kiem/blender/Sword.blend`, không theo tên `Sword_v001.blend` trong phiếu.

## Bước kế

A11: `Sword.spp` và bản đồ bake của kiếm.
