# Trạng thái, 25-12-2026

## Xong
| Mục | Bằng chứng |
|---|---|
| Dáng giáo theo concept | Viền trùng khoảng 0,90; lưỡi 0,94; mũi chân 0,80 |
| Lưới, UV | 97,4% tứ giác; 59 đảo, 0 chồng, 0 lật, phủ 69,2% |
| Màu | `Giao.spp`, 21 lớp; lệch bản tính tối đa 3/255 |
| Combo bản 16 | `anims/giao/web/index.html`; dựng lại từ đầu trùng 0,0 cm |
| Đi, chạy, né, nghỉ | Trang riêng từng bộ |
| Vào Unreal | 14 clip. Thử bấm phím ở phòng trống và trên đảo ngày 25-12: mọi phím đều ăn, quãng đi hai map khớp nhau |

## Chờ chủ dự án duyệt
1. Dáng đòn 4 và nhịp vai, ngực, đầu ở bản 16.
2. Váy và khăn của combo.
3. Né bản 2, cắm giáo nghỉ bản 1.
4. Hình thức cây giáo: đã cho xem, chưa có lời duyệt rõ ràng.

Người dùng đã nói "ổn" với 3 đòn đầu, và với động tác ở bản 12 trước khi ghép trang phục.

## Lỗi còn lại của combo bản 16
| Chỗ | Lỗi | Mức |
|---|---|---|
| Đòn 1, t = 89 | Tay giáp lướt qua khăn vai | Một nhịp rất ngắn |
| Đòn 1, t = 89–97 | Vải đổi hướng gấp lúc lộn | Thấy khi xem chậm |
| Đòn 2, t = 112 và 118; đòn 4, t = 146 | Chân phải lướt sàn khi đổi chỗ | Nhẹ |
| Đòn 4, t = 164,5–169 | Bàn tay trái chưa kịp xoay theo cán, lệch tới 84° ở t = 168,5 | Đúng lúc giáo nhanh nhất |
| Đòn 4, t = 169–172 | Thân thẳng hơn mẫu, mẫu cúi sâu hơn | Nhẹ |
| Đòn 4, lúc bay | Cán lướt qua thân 1 tới 2 khung | Nhẹ |
| Về thủ thế sau đòn 1 | Khăn chạm chân phải; đã đỡ hơn bản 15 | Nhẹ |
| Về thủ thế sau đòn 2 | Dáng cuối lệch thủ thế 1,6° | Chưa thấy giật |

## Lỗi còn lại của các bộ khác
- Đi, chạy, né, nghỉ: vải kiểu cũ, chân còn xuyên váy, **váy phất gắt lúc chạy**; chưa có nhịp phụ như bản 16.
- Lộn lui: mũi giáo lún sàn 5–17 cm trong 4 khung. Lộn tới: cẳng tay phải vặn quá mức khoảng 10 khung.
- Đá giáo lên: cán trượt qua ngón ở vài nhịp; 5 khung giáo không nằm trong tay nào.

## Chưa có trong game
- Bụi, nền vỡ, vệt chém. Nền vỡ trong ảnh mockup chỉ là hình tạm trong `h8_render.py`.
- Âm thanh riêng: đang mượn tiếng kiếm, **chưa ai nghe thử**.
- Nhảy, trúng đòn, đỡ, ngã, đánh khi đang chạy; clip vươn vai.
- Chưa đo FPS, chưa đóng gói, chưa thử tay cầm thật.

## Việc kế tiếp (đề xuất, chờ chủ dự án chọn)
1. Áp vải mới và nhịp phụ cho đi, chạy, né, nghỉ. `t1_vai.py` đang viết theo tên action của combo, cần tách phần đó và thêm xử lý clip lặp.
2. Hiệu ứng và tiếng cho cú giáng: xem `vfx/`.
3. Sửa bàn tay trái ở t = 164,5–169.
4. Các động tác còn thiếu. Cần video mẫu, tốt nhất có nhiều góc.

## Quyết định của chủ dự án
- Giáo cùng style với kiếm, dài như trong video (285 cm).
- Combo theo `spear slash new.mp4`: 3 đòn thường bấm nối, đòn 4 đánh mạnh có bật nhảy. Cách cắt đã duyệt. Hai combo trước **thay hẳn**.
- Thủ thế: giáo nằm sau lưng, lưỡi lớn chúc xuống bên phải nhân vật.
- Đòn 3: hai tay duỗi thẳng, khua dứt khoát. Đòn 4: trùng sâu như clip nhưng **không bành chân**, bổ bằng cạnh lưỡi, mũi cắm xuống đất, thân hướng về mũi giáo, tay trái gần chuôi.
- Nhân vật luôn có nhịp chuyển động ở các bộ phận khác, không đứng hình.
- Váy, khăn mềm, bay, ít ăn vào tay chân.
- Bỏ: cú vung cuối clip đi và chạy; đoạn đỡ đòn cuối clip né.
- Phân tích và duyệt mockup trước khi dựng. Tiến trình để trên **một trang index hiện có**.
- "Cho chơi thử" nghĩa là mở game Unreal.
