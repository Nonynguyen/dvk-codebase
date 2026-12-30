# L09: động vật

Trạng thái: lưới, texture, mã và dữ liệu đã có. **Mã C++ chưa biên dịch, vật liệu và chuyển động chưa chạy trong Unreal.** Mọi ảnh ở đây là Blender hoặc sơ đồ.

## Đã có

| Con | Tam giác | Ảnh |
|---|---|---|
| Quạ đậu / bay | 1.580 / 1.736 | `qua_dau.png`, `qua_bay.png` |
| Mòng biển đậu / bay | 1.584 / 1.832 | `mongbien_dau.png`, `mongbien_bay.png` |
| Chuột | 1.018 | `chuot.png` |
| Dơi bay / treo | 1.272 / 568 | `doi_bay.png`, `doi_treo.png` |

Sáu pha đập cánh mô phỏng bằng cùng công thức với vật liệu: `dap.png`. Chỗ đậu và đường chạy: `so_do.png`.

- 40 con: 14 quạ, 8 mòng biển, 10 chuột, 8 dơi. Không có chó.
- Bảy lưới instance, một actor, một Tick. Con đang đậu không tốn tính toán ngoài phép so khoảng cách.
- Tắt cả đàn khi máy quay ra xa (tính từ mép vòng lượn): chuột 40 m, dơi 90 m, quạ 250 m, mòng biển 400 m.
- Quạ, mòng biển bay khi người cách dưới 8 m, dơi 7 m, chuột chạy khi dưới 4 m. Chém trong 15 m cũng làm chúng giật mình.

## Cách nối (tệp của người khác, chưa sửa)

1. `b2_vat_lieu.py`: `sys.path.append(B.MT+'/script'); import l09_vat_lieu_ue as L9`, thêm `lambda: L9.m_fauna(khoi, VER)` vào danh sách trong `chinh()`.
2. `dvk_bang.py`: `MI['MI_Fauna'] = ('M_Fauna', _bo('T_Fauna'), {}, {})`, `SLOT['Fauna'] = {'M_Fauna': 'MI_Fauna'}`, thêm `('Fauna', 'Environment/Fauna')` vào `ds_luoi`. Tắt Nanite cho bảy lưới này, giữ màu đỉnh và UV1 khi nhập.
3. `b5_canh.py`: gọi `L9.dat_fauna(sinh, luoi)` sau `dat_vat()`. Actor phải ở gốc tọa độ.
4. Bài thử: tìm `ADVKFauna` bằng `TActorIterator`, đọc `LaySoLieu()` hoặc ghi `BaoSoLieu()`. Cần `XuyenTuong == 0`, `HoSan == 0`, `DiemHong == 0`; `ChamBay` nên nhỏ. Lúc thoát, dòng `DONG VAT: ...` tự ghi vào log.
5. Đo tốc độ khi không có thú: thêm `-DVKKhongThu`.
6. Nhà đổi hình thì chạy lại `python models/moi-truong/script/l09_diem.py`.

Không cần thêm module nào vào `DaoVongKiem.Build.cs`.

## Chưa đạt, chưa chắc

- `XuyenTuong` đo bằng tia ở độ cao khác tia chặn, nhưng dùng cùng va chạm của Unreal. Đồ vật không có va chạm thì chuột vẫn đi qua, bài thử không thấy được.
- Đoạn cuối lúc đáp đậu đi theo đường cong định sẵn và không dò va chạm; bình thường dài dưới 2,3 m, xuống từ phía trên.
- Chỗ đậu và chỗ treo tính theo khối thô của L02. Quạ và mòng tự hạ xuống mặt thật khi vào game, mất mặt đỡ thì bỏ điểm (đếm ở `DiemHong`). Dơi thì giữ nguyên chỗ nếu xà không có va chạm, nên L04 đổi kèo có thể làm dơi treo lơ lửng: phải nhìn lại bằng mắt.
- Đổi từ dáng đậu sang dáng bay là đổi lưới tức thời, không có động tác xòe cánh. Nhìn gần có thể thấy giật.
- Cánh quạ nhìn từ trên còn thấy ranh giữa lớp lông phủ và lông cánh. Dơi treo hơi cứng, mép cánh có góc nhọn. Cả hai chỉ hợp nhìn từ vài mét trở ra.
- Chưa có số đo mili giây. Dự đoán không đáng tin hơn số đo nên không ghi.

## Kết quả trong Unreal (31-12-2026)

- Đã biên dịch, 40 con chạy trong map. Hai lượt đi toàn làng cuối (`di3`, `di4`): xuyên tường 0, hở sàn 0, chỗ đậu hỏng 0; 26 và 27 lần giật mình bay, về đậu đủ.
- Lỗi đã sửa: chuột chui ra khỏi hang ở chỗ có đồ vật thì đứng trên nóc món đồ rồi tụt 27 cm; giờ chỉ chui ra khi mặt đỡ ngang sàn. `di1`, `di2` là các lượt trước khi sửa.
- Tốn trung bình 0,12 đến 0,13 ms mỗi khung.
- Chưa có ảnh chụp chuột trong Unreal.
