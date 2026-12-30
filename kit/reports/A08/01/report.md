# A08 / 01 / 2026-12-23

- Trạng thái đề xuất: ACTIVE. Nội dung thẻ đã đủ bằng chứng, chỉ còn chờ A06 PASS. Lập khi rà soát, bằng Python đọc FBX và bones.csv, không mở Blender.
- Tệp: `models/nhan-vat/blender/Knight_Rig.blend` thay cho Knight_v005, dựng bằng `models/nhan-vat/script/a08_rig.py`. Bản xuất đã đo: `models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx`.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Một gốc xuất | 1 | 1 (`root`), 142 xương, không xương mồ côi | Đạt | bones.csv |
| Xương trong FBX so với bones.csv | trùng tên và cha | 142/142 | Đạt | bones.csv |
| Xương điều khiển rời | không có | 140 xương biến dạng; hai xương còn lại là `root` và `Sword_R`, có chủ đích | Đạt | bones.csv |
| Scale | không bù 100 lần | mọi node trong FBX có scale 1 | Đạt | đọc FBX |
| Tay chân cân hai bên | theo tư thế gốc | xương thân, tay, chân, ngón lệch gương dưới 1 mm | Đạt | doi_xung.csv |
| Trục gập gối | gối lệch về phía mũi chân | lệch trước 5,2 mm ở cả hai chân | Đạt | tính từ bones.csv |
| Trục gập khuỷu | khuỷu lệch ra sau | lệch sau 41,1 mm ở cả hai tay | Đạt | tính từ bones.csv |
| Ảnh tư thế nghỉ | trước, bên, sau | có, vẽ từ lưới và xương trong FBX | Đạt | tu_the_nghi_3_huong.png |
| Ảnh thử khớp | có | có | Đạt bằng mắt | thu_khop.png |

## Ghi nhận

Váy, xích, lọn tóc, sao đeo không đối xứng (lệch 2,6 đến 72 mm); xích bên trái không có cặp bên phải. Lưới gốc cũng không đối xứng ở các phần này.

## Bước kế

Chốt A06 rồi ghi A08 PASS. Không cần UE.
