# A08 / 02 / 2026-12-23

- Trạng thái: đủ bằng chứng cho mọi điều kiện đạt của phiếu. Đề xuất PASS khi người điều phối chấp nhận hai điểm khác phiếu ở mục "Vấn đề còn lại". Agent rig (A09) thực hiện, không sửa status.json.
- Đầu vào: `models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx` (sha256 50ab3fc2, cùng tệp với `V3/`), so với `models/nhan-vat/blender/Knight_Rig.blend` (4f5ef3f5). Blender 5.2 chạy nền, UE 5.9.
- Thay đổi: không đổi lưới, xương hay FBX. Chỉ thêm số đo và ảnh. Lần 01 đo bản FBX trước khi khóa tam giác; lần này đo lại trên bản mới.
- Đã kiểm: Blender và cây xương trong UE. Chưa kiểm: không còn mục nào của phiếu này.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Gốc xuất | đúng 1 | 1 (`root`), đặt tại 0, 0, 0 | Đạt | do_a08_a09.json |
| Cây xương trong UE | trùng Blender | 142/142 xương trùng tên và cha | Đạt | ue_cay_xuong.json |
| Chuỗi thân | root, pelvis, spine_01, spine_02, chest, neck, head | đúng thứ tự; vai, tay, đùi, ống chân, bàn chân đúng cha | Đạt | bones.csv |
| Xương điều khiển rời | 0 | 0 | Đạt | bones.csv |
| Scale | không bù 100 lần | 0 xương có scale khác 1 trong UE; hệ số nhập 1 | Đạt | ue_cay_xuong.json |
| Chiều cao đế giày đến đỉnh đầu trọc | ghi lại | Blender 197,11 cm; đỉnh đầu trong UE 197,11 cm | Đạt | do_a08_a09.json, ue_cay_xuong.json |
| Chân đặt giữa sàn | giữa | đế ở z = 0; hai cổ chân cân quanh x = 0; theo trục trước sau cổ chân lùi 5,5 cm, mũi chân tới 2,5 cm | Đạt | do_a08_a09.json |
| Tay chân, ngón cân hai bên | cân | 29 cặp lệch gương 0,0 mm | Đạt | doi_xung_va_roll.csv |
| Bone roll hai bên | gương nhau | lệch tối đa 0,055 độ | Đạt | doi_xung_va_roll.csv |
| Khuỷu gập đúng phía | bàn tay ra trước | lúc nghỉ gập sẵn 17,3 độ; gập thêm 30 độ bàn tay ra trước 11,9 cm | Đạt | do_a08_a09.json |
| Gối gập đúng phía | bàn chân ra sau | lúc nghỉ gập sẵn 3,6 độ; gập thêm 30 độ bàn chân ra sau 7,9 cm | Đạt | do_a08_a09.json |
| Không gập ngược trong chuyển động | góc lớn hơn 0 | 17 clip: khuỷu 6,3 đến 128,9 độ, gối 2,5 đến 154,6 độ | Đạt | do_a08_a09.json |
| Khớp nằm giữa tay chân | gần tâm lát cắt | khuỷu 5,4 và 6,6 mm; cổ tay 1,3 và 1,8; cổ chân 6,7 và 7,3; gối 24,5 và 26,9 mm trên bề dày 117 đến 129 mm | Đạt, gối lệch nhiều nhất | do_a08_a09.json |
| Thử giới hạn | nâng vai, gập khuỷu, nắm tay, bước cao, quay cổ hai bên | đủ, mỗi tư thế 3 hướng | Đạt bằng mắt | thu_khop.png, nam_tay_va_quay_co.png |
| Về tư thế nghỉ | trùng ban đầu | sau 8 tư thế, lưới lệch tối đa 0,0006 mm | Đạt | do_a08_a09.json |
| Ảnh tư thế nghỉ | trước, bên, sau | có, kèm cây xương (cam là xương thêm) | Đạt | tu_the_nghi_3_huong.png |

## Vấn đề còn lại

- Phiếu ghi tên Knight_v005.blend. Dự án dùng `models/nhan-vat/blender/Knight_Rig.blend` (rig và trọng số trong cùng một tệp) thay cho Knight_v005 và Knight_v006. Không tạo thêm bản sao 126 MB.
- Các xương phụ (váy, xích, lọn tóc) lệch gương tới 72 mm ở `skirt_l_05`, vì váy gốc không đối xứng. Tay, chân, thân không bị.
- Tư thế nắm tay dùng 65 độ mỗi đốt cho bốn ngón, ngón cái để nguyên. Dáng nắm thật khi cầm kiếm xem ở `../../A09/02/can_vai_hong_tay.png`.

## Bước kế

A09 lần 02. Nếu FBX nhân vật đổi, chạy lại `script/tuthe.py`, `script/do.py`, `script/anh.py`.
