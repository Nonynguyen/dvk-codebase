# A09 / 02 / 2026-12-23

- Trạng thái: đủ số đo và ảnh trên bản lưới mới. Ba điều kiện đạt rõ. Điều kiện "thép không uốn như vải" đạt với các tấm rời, còn 4 mảnh liền phủ qua khớp vẫn uốn: cần người điều phối quyết có chấp nhận không, nên tôi chưa đề xuất PASS. Không sửa status.json.
- Đầu vào: `models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx` (sha256 50ab3fc2), `models/nhan-vat/blender/Knight_Rig.blend` (4f5ef3f5) thay cho Knight_v006.blend, 17 clip trong `models/nhan-vat/fbx/Hair_xuong/Anim_v3*`. Blender 5.2 chạy nền.
- Thay đổi: không đổi trọng số. Trọng số trong FBX mới trùng Knight_Rig (lệch 0).
- Đã kiểm: 8 tư thế thử và 138 khung lấy từ 17 clip, đo trên cả 66 lưới. Chưa kiểm: xem mục "Phải xem trong UE".

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Đỉnh chưa gán | 0 | 0 trên 86.078 đỉnh, 66 lưới | Đạt | weights.csv |
| Tổng trọng số mỗi đỉnh | 0,99 đến 1,01 | 1,000 đến 1,000 | Đạt | weights.csv |
| Số xương mỗi đỉnh | tối đa 4 | 4 | Đạt | weights.csv |
| Tấm giáp rời: vai, cánh vai, bao khuỷu, bao tay, mu bàn tay, ngón, vòng cổ, mũi giày, gót | không biến dạng | sai lệch so với vật cứng 0,00 mm ở mọi dáng | Đạt | weights.csv |
| Mắt xích | không uốn | tối đa 1,28 mm trên một mắt (chains_tay_2, khuỷu gập hết cỡ) | Đạt | weights.csv |
| Mảnh liền phủ qua khớp: giap_body, giap_bap_chan, giap_chan, giap_xich | không uốn như vải | có uốn: 1% cạnh giãn hoặc co quá 69%, 64%, 90%, 226% ở dáng xấu nhất | Chưa đạt theo nghĩa chặt | weights.csv, kiem_goi.png |
| Ngón tay không kéo bàn tay kia | 0 | 0 đỉnh có trọng số của tay kia; gập từng ngón, tay kia dịch 0,000 mm | Đạt | do_a08_a09.json |
| Ngón không kéo ngón bên | nhỏ | tối đa 6,0 mm tay trái, 10,3 mm tay phải (cạnh ngón áp út, gập 45 độ mỗi đốt) | Đạt, xem ghi chú | do_a08_a09.json |
| Năm tư thế: cầm cán, giơ tay, xoay thân, bước dài, nghỉ | ảnh 3 góc | có | Đạt bằng mắt | nam_tu_the.png |
| Vai với khăn, ngón cái, mép váy, xích hông | xem gần | có, không thấy rách hay xoắn | Đạt bằng mắt | can_vai_hong_tay.png |
| Về nghỉ | trùng ban đầu | lệch 0,0006 mm | Đạt | do_a08_a09.json |

Ghi chú:
- giap_body là áo giáp ngực liền một mảnh tới eo, giap_bap_chan là ống chân có phần chóp phủ gối, giap_chan là ống giày cao, giap_xich là lớp áo xích. Mô hình gốc không tách tấm ở eo và gối, nên giữ cứng tuyệt đối thì giáp sẽ cắt vào da. Phần chóp gối đi theo xương nửa góc `calf_half`.
- Vải giãn nhiều nhất: váy 357% và khăn 243% (1% cạnh xấu nhất), ở SlashHeavy khung 50 và Combo5 khung 5.

## Vùng chỉnh tay

Mép giáp dưới nách phải; da dưới áo ngực; eo váy giáp; mông dưới váy (bám pelvis); ống chân trên khớp gối (calf_half); cẳng tay phải (cứng theo lowerarm_twist_01_r); ba dải ngang của khăn; đinh treo xích lưng; tóc (SK_Hair, có ngưỡng chạm cổ áo).

## Vấn đề còn lại

- Hạn chế đã biết, người điều phối quyết không sửa: ở cạp váy và nếp hông (cao 0,74 đến 1,18 m khi nghỉ) vải cắt nhau và cắt chân. SlashHeavy khung 41 đến 51: tới 52 đỉnh với giáp giày, 97 đỉnh với da. Jump khung 8 đến 10: 89 đỉnh với da. Xem trong UE ở góc chơi không thấy lỗi rõ (`../../A10/ue_combo5/tong_manh_nhay.jpg`).
- Khuỷu gập 120 độ còn 77% thể tích, vai 90% (số của lần 01, trọng số không đổi).
- Khi nắm tay và gập cổ tay phải 20 độ, lộ một vệt da khoảng 1 cm giữa găng và ống tay ở mặt trong cổ tay (`../../A08/02/nam_tay_va_quay_co.png`, ô đầu). Chưa thấy ở dáng cầm kiếm.
- Ảnh tư thế tính lại pháp tuyến nên có một vệt tối nhỏ ở lưng váy. Vệt này không có trong FBX: pháp tuyến gốc không gãy ở đó.

## Phải xem trong UE

1. Mắt trong của cổ tay phải khi gập (AS_Slash, AS_Combo2), góc gần.
2. Gối và ống giày lúc co chân: AS_Jump khung 8 đến 12, AS_SlashHeavy khung 41 đến 51, góc bên.
3. Nách phải và khăn vai lúc giơ kiếm: AS_SlashHeavy khung 20 đến 35.
Tôi chụp ba mục này trong lượt A10 lần 02.

## Bước kế

A10 lần 02 và A13 lần 02. Đổi lưới hoặc trọng số thì chạy lại `script/do.py` và `script/anh.py`.

## Quyết định của người điều phối (23-12-2026)
Chấp nhận `giap_body`, `giap_bap_chan`, `giap_chan`, `giap_xich` uốn theo khớp: lưới gốc là một mảnh liền qua eo và gối, giữ cứng thì cắt vào da. Đã xem `kiem_goi.png`, dáng gập tự nhiên. Các tấm rời vẫn cứng tuyệt đối.
