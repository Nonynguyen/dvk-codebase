# L06: mặt phố, đường bến, cỏ

Ngày 31-12-2026. Trạng thái: xong ở Blender, **chưa thử trong Unreal**.

## Đầu ra

- `models/moi-truong/fbx/Village/SM_Pho_{ChinhTay,ChinhDong,Cho,Gieng,Ben,Hoi}.fbx`
- `models/moi-truong/bo-tri/de-xuat/placements_lang_pho.json` (6 vật, gốc 0,0,0, `collide: false`), `de-xuat/placements_grass.json`
- Script: `l06_pho.py`, `l06_co.py` (chạy sau l06_pho), `l06_render.py`, `l06_xem.py` trong `models/moi-truong/script/`.

Phố tách hai mảng ở V05. Slot là `M_LangPho`, **không** phải `M_LangDaLat`: ở lưới phố kênh A là độ phủ và G là bùn tro, khác quy ước nhà, nên cần vật liệu riêng.

## Độ lệch với địa hình thật (`do_lech.json`)

Đo trên FBX đã xuất rồi nhập lại, bắn tia xuống 9 mảnh `SM_IslandTerrain_*`. Lấy điểm dày khoảng 4 cm trên mặt phố và mọi đỉnh địa hình nằm dưới phố.

| Lưới | Tam giác | Khe nhỏ nhất (cm) | Trung bình | Lớn nhất |
|---|---|---|---|---|
| ChinhTay | 18.450 | 1,20 | 1,43 | 1,67 |
| ChinhDong | 28.374 | 1,20 | 1,45 | 1,78 |
| Cho | 10.966 | 1,20 | 1,47 | 1,68 |
| Gieng | 1.922 | 1,20 | 1,40 | 1,50 |
| Ben | 27.454 | 1,20 | 1,43 | 1,67 |
| Hoi | 8.916 | 1,20 | 1,43 | 1,65 |

- 1.745.227 điểm: 0 điểm bị địa hình đâm qua, 0 điểm nổi quá 2 cm.
- Thử phép đo bằng lỗi giả trên SM_Pho_Cho: hạ 1,5 cm thì báo 43.111 điểm bị đâm, nâng 0,6 cm thì báo 172.435 điểm quá 2 cm.
- Lưới bám tia bắn vào địa hình thật, không bám `L.cao`: heightfield 50 cm lệch lưới thật tới -4,3 và +2,9 cm ở vài chỗ (98% nằm trong 0,15 cm).
- Các mảng dùng chung lưới ô 25 cm, mỗi ô một chủ, nên không chồng nhau.

## Cỏ (`co.json`)

27.779 cụm gốc, bỏ 2.726 (1.394 trong và sát nhà 1 m, 1.332 trên phố, chợ, lối giếng, bến, khu hội). Thêm 687 cụm mép nhà, 610 cụm khe đường. Còn 26.350. Kiểm lại: 0 cụm trong nhà, 0 cụm cũ trong lòng đường. Tệp gốc không đổi.

## Ảnh

`cho.jpg`, `dong.jpg`, `gieng.jpg`, `ben.jpg`, `hoi.jpg`, `mep.jpg`: Blender EEVEE, cây và cỏ thật, nhà là khối thô L02. `mat_bang.jpg`: mặt bằng vẽ bằng numpy, chấm xanh là cỏ dại.

## Chưa đạt, chưa chắc

- Địa hình dùng Nanite. Khe chỉ 1,2 đến 1,8 cm nên ở xa Nanite đơn giản hóa hai lưới khác nhau có thể gây nhấp nháy. Cần nhìn từ P14 và 4 điểm ngắm. Nếu có, tăng `NANG` trong `l06_pho.py` hoặc thêm Pixel Depth Offset.
- Chưa có lối mòn từ phố vào cửa từng nhà ở khu phố; chờ vị trí cửa của L04.
- Cỏ dại chừa lối ở giữa mặt tiền; nhà có cửa lệch thì phải chạy lại với vị trí cửa thật.
- Sạp chợ và nhà L02 đổi vị trí thì chạy lại `l06_pho.py`, rồi `l06_co.py`.
- `a16_grassclear.py` ghi lại tệp cỏ gốc; chạy nó thì phải chạy lại `l06_co.py`.
- Vũng nước là mặt bóng trong vật liệu, không có mặt nước riêng.
