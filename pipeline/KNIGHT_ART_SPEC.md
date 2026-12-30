# Chuẩn mỹ thuật nữ hiệp sĩ (chủ dự án chốt 2026-12-23)

Nguồn (chỉ đọc): `E:\Model\Ghostblade fix new\01_REF\01_CONCEPT\` Screenshot 2025-02-19 205834, 205848, 205900, 205921, 205939, 205958, 210446, 210509 và `02_CLOTHING\` 205950, 210537. Chủ dự án yêu cầu "làm theo đúng concept này". Khi kit/ hoặc hợp đồng mock nói khác về NGOẠI HÌNH nhân vật, file này thắng. Mã màu là ước lượng bằng mắt từ ảnh có ánh sáng ấm, sẽ tinh chỉnh khi so cùng góc.

| Phần | Mesh / vật liệu gốc | Vẻ ngoài theo concept | Màu gợi ý | Metal | Rough |
|---|---|---|---|---|---|
| Giáp thân, vai, tay, cổ | armor_upper1 | Thép tối ánh lam-tím, dập búa, nứt, cạnh sáng bạc | #4A4E5E, cạnh #A9AEBB | 1 | 0,30–0,45 |
| Hoa văn trên giáp | nằm trong normal/high của giáp | Vàng cổ, chạm nổi: ngực, bụng, cổ, lưng, đỉnh vai, gối | #B8862F | 1 | 0,30 |
| Giáp chân, giày | blinn29 | Thép ánh tím-lam, gối có hoa văn vàng, móc vàng ở mũi và gót giày | #565A72 | 1 | 0,30–0,40 |
| Vảy rồng hông/đùi | armor_dragon, giap_canh_chim_* | Vảy thép tối, viền sáng | #3E424D | 1 | 0,40 |
| Giáp xích tay phải | giap_xich (blinn35) | Lưới xích thép đen | #2B2D33 | 1 | 0,45 |
| Dây xích, vòng tay, hoa treo | chains_*, vong_tay*, star*, moc_khoa_* (blinn31) | BẠC TỐI, không phải vàng | #6E7078 | 1 | 0,35 |
| Đá quý | vien_ngoc và đá ở vòng cổ | Xanh dương trong | #0E5C8F | 0 | 0,08 |
| Váy trên (armor_dress) | blinn34 | Xanh chàm xám, chân váy nhạt dần, họa tiết ren chìm, viền VÀNG | #3F4A6B xuống #8E9DBD | 0 | 0,35 |
| Váy dài, khăn vai | dress, khan (blinn34) | Voan xanh nhạt hơi trong, ánh lụa, ngọn chuyển tím nhạt, viền VÀNG | #7FA3CF xuống #A9A3CC | 0 | 0,30 |
| Vòng da cổ tay trái | mieng_vai_tay (bộ texture armor_upper1) | Xanh nhạt với viền và hoa văn vàng | #8FAAC6 | 0 | 0,5 |
| Găng tay phải | hand_low, vong_tay_da (blinn31) | Thép và da tối, liền với giáp tay | #2E3038 | 0,8 | 0,45 |
| Da | body1, head | Trắng hồng, tai và má ửng, môi đỏ hồng | #EBCDBE | 0 | 0,45 |
| Mắt | eyes1 | Xanh lam | #4A68B5 | 0 | 0,08 |
| Tóc | (chủ dự án đang làm) | XÁM BẠC, bện tết quanh đầu, búi thấp sau gáy, lọn rơi hai bên mặt | #9A9DA6 | 0 | 0,45 |

## Kiếm theo concept (chủ dự án chốt: làm đúng concept, thay mức 100 cm trong A07)
Ước lượng từ 205900.png (621x885): người từ đế giày tới đỉnh đầu khoảng 640 px = 1,975 m, tức khoảng 3,1 mm/px. Sai số khoảng ±5 cm do phối cảnh và đầu cúi.

| Phần | Đo trên ảnh | Kích thước dùng |
|---|---|---|
| Tổng dài | khoảng 515 px | 156 cm |
| Lưỡi, từ mép dưới chắn tay tới mũi | khoảng 370 px | 113 cm |
| Chuôi gồm cán, đuôi, chắn tay | phần còn lại | 43 cm (cán xoắn khoảng 32 cm) |
| Bề ngang chắn tay | khoảng 92 px | 28 cm |
| Bề rộng lưỡi | khoảng 30 px sát chắn tay, 18 px ở giữa | 8 cm ở gốc, 5,5 cm giữa, thon tới mũi |

Cán: các dải bạc-lam xoắn ốc rõ khối. Đuôi: khối vàng chạm (210509.png, ngay dưới bàn tay). Chắn tay: vàng cổ, hai đầu loe vuông vát, mặt chạm hoa văn trên nền tối. Gốc lưỡi: khiên vàng nhọn chỉ xuống, viền nổi, chữ/hoa văn vàng chạy dọc rãnh khoảng 1/3 lưỡi. Lưỡi thép tối, cạnh sáng.
Gốc tọa độ: điểm nắm của tay phải, trên cán, cách mép trên chắn tay khoảng 8 cm về phía đuôi. Mũi +Z, cạnh chém ±X.
Đề bài vẫn là cầm một tay, một nhát chém: giữ cầm một tay.

## Phụ kiện có trong concept, chưa có trong model (dựng mới, là mesh RỜI)
Chủ dự án yêu cầu làm đúng concept nên dựng thêm: SM_Crown (vương miện bạc gắn đá xanh), SM_EarFeather (chùm lông vũ xanh nhạt sau tai phải của nhân vật; các hạt đá xanh thuộc vương miện, không thuộc lông vũ), SM_Lotus (hoa sen xanh cuống dài, tay trái). Gắn theo xương, bật/tắt được, không gộp vào SK_NuHiepSi. Tóc bện và búi: chủ dự án đang tự làm, KHÔNG dựng thay.

## Giữ nguyên
Hình khối model của chủ dự án. Ảnh Gemini_Generated_Image dùng tham khảo độ thật của da, vàng chạm và vương miện; chỗ nào khác tượng thì theo ảnh tượng. Chỉ đổi vật liệu và texture. Vải dùng bản đục hoặc gần đục trong game (translucent chỉ thử sau).
