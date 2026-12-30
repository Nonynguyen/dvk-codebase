# L08. Đồ vật

## Đã làm
- 80 mẫu `SM_LangDo_*` trong `models/moi-truong/fbx/VillageProps/` (81.110 tam giác cả bộ). 32 mẫu lớn có UCX, 48 mẫu nhỏ không va chạm. Mẫu nhỏ dưới 1.500, mẫu lớn dưới 8.000 tam giác (nặng nhất: MangCo 2.660). Nhiều hơn mức 45–60 đã giao; 79 mẫu dùng trong làng, `Giap` chỉ dùng ở bãi trận.
- Atlas `T_LangDo_BC/_N/_ORM` 2048, 28 ô, vẽ bằng công thức, không dùng ảnh tải về.
- Bày 294 món, 121 món có va chạm: `models/moi-truong/bo-tri/de-xuat/placements_lang_do.json`. Có thêm khóa `tua` (san, do, sap, dat, treo) để kiểm.

| Nơi | Món | Nơi | Món |
|---|---|---|---|
| Quán ăn | 29 | Nhà dân 1, 2, 3, 4 | 7, 6, 6, 6 |
| Quán rượu | 27 | Lò bánh, tiệm dược | 8, 8 |
| Lò rèn | 23 | Chuồng ngựa | 9 |
| Hiệp hội | 21 | Nhà gác cổng | 7 |
| Kho hàng | 32 | Tháp canh | 5 |
| Nhà nguyện | 20 | Chợ và giếng | 43 |
| Dọc phố | 29 | Khu hội | 8 |

## Kiểm (`l08_kiem.py -- do`, số liệu ở `kiem.json`)
Đo bằng FBX đã xuất, lưới địa hình thật và khối của `l02_khoi_tho.py`. Kết quả 0 lỗi.
- Lơ lửng tối đa 6 mm (ngưỡng 12). Vật trên đất dốc chìm tối đa 65 mm (ngưỡng 80); vật trên sàn, bàn ngưỡng 15 mm.
- Không đè nhau quá 2,5 cm, không đè tường quá 3 cm, cách đường đi thử từ 0,8 m mỗi bên (cầu thang tháp canh 0,5 m), không lấn lòng phố.
- Miễn kiểm: hàng trên mặt sạp không tính vào lòng phố; cụm tên cắm không tính đè; biển hiệu và cờ treo được ăn vào tường tới 6 cm.

## Cần người điều phối xử lý
1. **Sạp ở (-3742, 6320) nằm trong nhà quán ăn.** Script đặt sạp chỉ tránh đường và cửa, không tránh nhà. Nên bỏ. Tôi không bày hàng lên sạp này và bỏ nó khi kiểm; bàn tròn ở (4,5; 1,7) trong quán ăn sẽ đè lên nó nếu giữ lại.
2. **Năm sạp lấn lòng phố** (mép cách tim dưới 2,5 m): (-4020, 7358) 1,78 m; (-4780, 6042) 1,28 m; (-1300, 7520) 2,31 m; (-900, 8260) 1,79 m; (2200, 7960) 1,24 m. Dời sạp thì chạy lại `l08_dat.py`; sạp dời quá 1,5 m thì hàng của nó bị bỏ, phải sửa bảng `SAP` trong `l08_goc.py`.
3. Bệ gỗ trong khối thô lò rèn chỉ cách đường đi thử khoảng 0,5 m; tôi không để đồ lên đó.
4. Nhóm `lang_do`, `lang_tran` cần được khai trong `cau_hinh.json` và `b5_canh.py`; slot `M_LangDo` cần vật liệu.
5. Nhà chi tiết của L04 lệch khối thô thì phải chạy lại kiểm; đồ treo (biển hiệu, cờ) dễ lệch nhất. Lớp mặt phố của L06 dày thêm bao nhiêu thì đồ ngoài phố chìm bấy nhiêu.

## Chưa đạt, chưa thử
- Chưa nhập Unreal: chưa thử va chạm, màu đỉnh, tốc độ.
- Rào ghế nhà nguyện dồn hai bên cửa, không chặn giữa, vì phải chừa lối đi.
- Vải, cờ rách có mép răng cưa theo ô lưới; vỏ tròn của giỏ, bao nhìn sát thấy cạnh.
- Ảnh trong nhà dùng khối thô, màu tường là màu giả.

## Chạy lại
`l08_tex.py` (python), rồi trong Blender: `l08_do.py`, `l07_tran.py`, `l08_dat.py`, `l08_kiem.py -- do`, `l08_xem.py -- bang 1..4 | nha <mã> | cho`. Ảnh ở `anh/`.
