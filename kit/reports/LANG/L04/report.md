# L04: bảy công trình lớn, bản chi tiết

Trạng thái: xong phần Blender, chưa xem trong Unreal.

| Công trình | Tệp | Tam giác | UCX (FBX / l02) | Lệch UCX | Mảnh tự bỏ vì lơ lửng | MB |
|---|---|---|---|---|---|---|
| Hiệp hội | SM_Lang_HiepHoi | 79.452 | 259 / 259 | 0.0000 m | 2 | 4.1 |
| Nhà nguyện | SM_Lang_NhaNguyen | 45.194 | 50 / 50 | 0.0000 m | 0 | 2.2 |
| Lò rèn | SM_Lang_LoRen | 36.092 | 45 / 45 | 0.0000 m | 0 | 1.7 |
| Quán rượu | SM_Lang_QuanRuou | 78.956 | 244 / 244 | 0.0000 m | 6 | 3.9 |
| Quán ăn | SM_Lang_QuanAn | 65.548 | 186 / 186 | 0.0000 m | 5 | 3.2 |
| Kho hàng | SM_Lang_KhoHang | 44.158 | 115 / 115 | 0.0000 m | 1 | 2.2 |
| Tháp canh | SM_Lang_ThapCanh | 18.506 | 58 / 58 | 0.0000 m | 2 | 0.9 |

Tệp: `models/moi-truong/fbx/VillageHouse/`, `models/moi-truong/blender/Village_<mã>.blend`. Mã: `l04_bo.py` (bộ mô-đun), `l04_dang.py` (dáng từng nhà), `l04_nha.py` (ghép, kiểm, xuất), `l04_kiem.py` (đối chiếu FBX), `l04_xem.py` (render).

## Kiểm

- FBX nhập lại: tên, số UCX, vị trí UCX so với l02, slot, UV, màu đỉnh, giới hạn 80.000 tam giác. 21/21 tệp không lỗi (`kiem/fbx.json`).
- Lơ lửng: mỗi mảnh phải cắt hoặc cách mảnh khác không quá 1,2 cm và nối được tới móng. Mảnh không nối được bị bỏ trước khi xuất, nên cột "tự bỏ" là số đã xóa, không phải số còn sót.
- Đường đi: khối nhân vật bán kính 34 cm quét dọc đường đi thử, tính các mảnh nhìn thấy nhô ra ngoài va chạm.

| Điểm ngắm | Mảnh lấn khối nhân vật | Tay máy | Tia giữa | Lưới tia bị che |
|---|---|---|---|---|
| Quán ăn | không | 3.06 m | thông | 27% |
| Quán rượu | không | 2.13 m | thông | 4% |
| Hiệp hội | không | 3.03 m | thông | 27% |
| Tháp canh | có: dam/GoDam, 3 mẫu | 3.04 m | thông | 10% |

Nhà nguyện, lò rèn, kho không có mảnh lấn. Phần trăm che đo trên lưới tia giữa khung, không phải cả khung hình.

## Chưa đạt, chưa đẹp

- Tháp canh: dầm mép ô thang dưới sàn chòi còn cách tâm nhân vật 33 cm (cần 34) ở 3 mẫu, cao 1,94 m. Dầm không có va chạm nên không chặn người, có thể sượt đỉnh đầu.
- Quán rượu: tay máy bị khối va chạm đẩy còn 2,13 m, có mảnh cách ống kính 11 cm. Cần xem trong Unreal.
- Để dành khung nhìn, `don_ngam` xóa hoặc cắt cụt vài xà, cọc cháy ở bốn điểm ngắm.
- Hiệp hội và quán rượu sát trần 80.000 tam giác; đã bớt chi tiết nhỏ. Chưa làm LOD.
- Trong nhà mới có kiến trúc và gạch vụn; đồ đạc thuộc nhánh đồ vật.

## Đề nghị

- Kế hoạch ghi vữa quán ăn vàng đất, tiệm thuốc xanh xám; T_LangVach chỉ có một màu xám be. Nên làm hai instance màu trong Unreal.
- l02: `nha(cs>1)` chỉ mở lỗ cửa sổ tầng thấp nhất. Tôi thêm cửa sổ tầng trên ở phần nhìn thấy; va chạm ở đó vẫn là tường kín, tên bắn không lọt.
- Đồ thị graphify chưa cập nhật vì nằm ngoài cột được ghi; người điều phối chạy `graphify update .`.

Chạy lại từ gốc repo (Blender lấy từ `moi_truong.sh`):

    "$DVK_BLENDER" -b --factory-startup -t 6 --python-exit-code 1 -P models/moi-truong/script/l04_nha.py -- tat_ca
    "$DVK_BLENDER" -b --factory-startup -t 6 --python-exit-code 1 -P models/moi-truong/script/l04_kiem.py

l02 đổi thì chạy lại hai lệnh này: khối, cửa, cầu thang và UCX đều import từ l02.
