# A05 / 01 / 2026-12-23
- PASS. Làm trước theo yêu cầu "nhân vật trước" dù A02 còn chờ tóc. Bản làm việc: models/nhan-vat/blender/Knight_v003.blend (HIGH, LOW, REJECTED). Quay lại: Knight_v002.blend

| Phép thử | Mong đợi | Thực tế | Kết quả | Bằng chứng |
|---|---|---|---|---|
| Tam giác 11 mesh xích | tối đa 57.715 | 57.584 (từ 288.576, giảm 80,0%) | Đạt | chains_compare.csv |
| Lệch bề mặt | - | tối đa 0,26 mm | - | chains_compare.csv |
| Nhìn ở 1 m trước, sau | Còn lỗ mắt và viền | Còn | Đạt | cmp_1m.png |

Cách làm: lấy mẫu lại lưới 12x12 của từng mắt (1.002 mắt), giữ vị trí, độ xoắn, UV. chains_4/5/6 dùng 8x4, còn lại 6x4. 6 đoạn thấp hơn mức 8–12 gợi ý trong phiếu; 8x4 cho tất cả sẽ là 64.128, vượt mục tiêu.

## Ngoại lệ
- giap_canh_tay_02 là giáp bắp tay phải (file gốc "Armor_ bap tay"). Vị trí gốc bị hạ thẳng 0,947 m. Đã nâng về bắp tay, 5/522 đỉnh nằm trong thân. Chủ dự án xác nhận đúng ngày 2026-12-23. upper_arm_fit.json, cmp_misc.png
- mong_tay: 5 móng, rộng khoảng 0,9 m, nằm ngoài thân, 12.728 tam giác. Chủ dự án xác nhận không cần giữ (2026-12-23). Không xuất; bản sao vẫn nằm trong REJECTED của v003, tệp gốc không đổi.

## Bổ sung
- Ảnh nghiêng 1 m và trước/sau/nghiêng 3 m, cùng góc máy, hàng trên v002, hàng dưới v003: hình khối như nhau, đốm sáng trên xích nhỏ và đều hơn. Đạt bằng mắt. cmp_nghieng_3m.png
- Bake phần xích: không bake lại. UV giữ nguyên nên dùng map PK có sẵn; render với map này không thấy vệt trên xích ngực và lưng. ../../A11/01/lan1_toan_than.png

## Đã gỡ
A02 đã chốt tóc ngày 2026-12-23, A05 chuyển PASS.
