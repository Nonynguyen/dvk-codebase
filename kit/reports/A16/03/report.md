# A16 / 03 / 2026-12-23

- Trạng thái: PASS, người điều phối chốt 23-12-2026. Riêng chiều về ở tốc độ thật chưa chạy, xem mục cuối.
- Thực hiện: agent môi trường UE. Không sửa status.json, không đánh PASS.
- Đầu vào: map `/Game/DVK/V2/Maps/LV_DaoVongKiem_V2` lưu lúc 23:16 ngày 23-12-2026, UE 5.9, bản editor `-game`, 1920x1080, RTX 3080.
- Thay đổi so với lần 02: thêm khối va chạm cho rễ lớn và gốc cây cạnh đường, dời 5 cụm vũ khí. Địa hình, bờ và biển giữ nguyên. Bản khối thô vẫn còn ở `/Game/DVK`; tệp trước khi sửa ở `A18/03/truoc` và `A19/03/truoc`.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Đi P01 đến P10, tốc độ thật 180 cm/s | liền, không kẹt, không rơi | 213,4 m trong 118,6 s; kẹt 0, rơi 0, dịch chuyển cưỡng bức 0 | Đạt | A16/03/di_P01_P10/dvktest.txt |
| Đi P10 đến P18, tốc độ thật | như trên | 146,5 m trong 81,5 s; kẹt 0, rơi 0, dịch chuyển cưỡng bức 0 | Đạt | A16/03/di_P10_P18/dvktest.txt |
| Đi về P18 đến P01 | như trên | chạy về không kẹt, không rơi, nhưng ở lượt nhanh 6 lần và trước khi thêm khối va chạm ở rễ, gốc cây | Đạt ở lượt cũ | A21/01/route/test_log.txt |
| Chân so với cao độ route.csv | bám đất | -6 đến +2 cm ở 17 mốc | Đạt | A16/03/route_toc_do_that.csv |
| Mốc đầu không nằm dưới nước | cao hơn 0 | chân thấp nhất trên tuyến 202 cm, mặt biển ở 0 | Đạt | dvktest.txt |
| Tường chặn ra biển | không lọt, không rơi | chạy thẳng ra biển 5 hướng, mỗi hướng 20 s: dừng sau 16,7 đến 27,3 m (không chặn thì 84 m), chân thấp nhất 45 cm trên mặt biển | Đạt | A16/03/tuong_bien/dvktest.txt |
| Đá, cây hở chân trên 10 cm | 0 | 0 vật đảo | Đạt | dvktest.txt, các dòng DAT |
| Hiển thị va chạm tại P01, P10, P18 | bám mặt đất | bám mặt đất ở cả ba ảnh | Đạt bằng mắt | A16/01/ue_v2/va_cham_P01.png, va_cham_P10.png, va_cham_P18.png |
| Thấy biển tại bờ | có | thấy mặt nước và chân trời | Đạt bằng mắt | A16/01/ue_v2/P01_bien.png |
| Thấy biển qua một khe cây | có | P04, hướng 237 độ | Đạt bằng mắt | A16/01/ue_v2/P04_khe_cay_bien.png |

Bàn giao: `models/moi-truong/blender/Island.blend`; nền đảo và bờ biển trong map V2; ba ảnh va chạm ở trên.

## Vấn đề còn lại

- Chiều về P18 đến P01 ở tốc độ thật, sau khi thêm khối va chạm, đang chờ lượt khóa UE. Kết quả sẽ thêm vào `A16/03/chay_P18_P01`.
- Ảnh va chạm và ảnh biển chụp trước khi thêm khối ở rễ. Địa hình không đổi nên vẫn đúng cho phiếu này; ảnh mới sẽ có cùng lượt chụp A17-A19.
- Ảnh khe cây: nhân vật đang ở giữa một động tác. Không ảnh hưởng việc thấy biển.

## Bước kế

A17, A18, A19 phần hình học, số lượng và va chạm.
