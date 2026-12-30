# L05: tám công trình nhỏ, sạp, giếng, cổng, cầu tàu

Trạng thái: xong phần Blender, chưa xem trong Unreal. Ảnh và số liệu kiểm nằm chung ở `../L04/`. Cách kiểm và mã: xem `../L04/report.md`.

| Công trình | Tệp | Tam giác | UCX (FBX / l02) | Lệch UCX | Mảnh tự bỏ vì lơ lửng | MB |
|---|---|---|---|---|---|---|
| Chuồng | SM_Lang_ChuongNgua | 54.934 | 59 / 59 | 0.0000 m | 7 | 2.6 |
| Nhà gác cổng | SM_Lang_NhaGacCong | 35.496 | 65 / 65 | 0.0000 m | 0 | 1.6 |
| Nhà dân 1 | SM_Lang_NhaDan1 | 25.792 | 57 / 57 | 0.0000 m | 0 | 1.3 |
| Nhà dân 2 | SM_Lang_NhaDan2 | 41.788 | 29 / 29 | 0.0000 m | 3 | 2.0 |
| Nhà dân 3 | SM_Lang_NhaDan3 | 24.030 | 80 / 80 | 0.0000 m | 3 | 1.2 |
| Nhà dân 4 | SM_Lang_NhaDan4 | 52.294 | 27 / 27 | 0.0000 m | 7 | 2.5 |
| Lò bánh | SM_Lang_LoBanh | 33.858 | 70 / 70 | 0.0000 m | 3 | 1.7 |
| Tiệm thảo dược | SM_Lang_TiemDuoc | 40.224 | 108 / 108 | 0.0000 m | 1 | 2.0 |
| Sạp | SM_Lang_Sap | 1.880 | 2 / 2 | 0.0000 m | 0 | 0.1 |
| Sạp B (cháy) | SM_Lang_Sap_B | 980 | 2 / 2 | 0.0000 m | 0 | 0.1 |
| Sạp C (mái rơm) | SM_Lang_Sap_C | 3.846 | 2 / 2 | 0.0000 m | 0 | 0.2 |
| Giếng | SM_Lang_Gieng | 5.654 | 13 / 13 | 0.0000 m | 0 | 0.3 |
| Cổng làng | SM_Lang_CongLang | 1.744 | 2 / 2 | 0.0000 m | 1 | 0.1 |
| Cầu tàu | SM_Lang_CauTau | 10.408 | 19 / 19 | 0.0000 m | 0 | 0.4 |

## Kiểm

- FBX nhập lại: không lỗi. Các nhà này không có đường đi thử trong l02 trừ chuồng (không mảnh nào lấn).
- Bóng đen: `../L04/bong_den.png`, 15 nhà phân biệt được bằng mắt.
- Cầu tàu được miễn phép kiểm lơ lửng tự động vì cọc không có móng để nối; đã xem bằng mắt.

## Chưa đạt, chưa đẹp

- Thanh lanh tô gỗ còn chồng lên vành vòm cung ở nhà gác cổng và lò bánh.
- Lò bánh: viên đá góc trắng tương phản mạnh với gạch đỏ.
- Nhà dân 2: mái cỏ mặt sau tối.
- Phép kiểm lơ lửng đã bỏ một xà đổ ở chuồng và ba ván sàn ở nhà dân 3.
- Cánh cổng làng thiếu một bản lề (bị bỏ vì không chạm trụ).

Chạy lại từ gốc repo (Blender lấy từ `moi_truong.sh`):

    "$DVK_BLENDER" -b --factory-startup -t 6 --python-exit-code 1 -P models/moi-truong/script/l04_nha.py -- tat_ca
    "$DVK_BLENDER" -b --factory-startup -t 6 --python-exit-code 1 -P models/moi-truong/script/l04_kiem.py

l02 đổi thì chạy lại hai lệnh này: khối, cửa, cầu thang và UCX đều import từ l02.
