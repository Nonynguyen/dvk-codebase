# L03: 12 bộ vật liệu làng và công thức M_Lang

Ngày 31-12-2026. Trạng thái: xong ở Blender và numpy, **chưa thử trong Unreal**.

## Đầu ra

- `models/moi-truong/textures/Village/T_Lang{Da,Gach,Vach,GoDam,VanGo,GoChay,Ngoi,NgoiDa,Rom,Sat,DaLat,BunTro}_{BC,N,ORM}.png`: 36 tệp, 2048, 278 MB.
- `models/moi-truong/script/l03_tai.py` (tải), `l03_texture.py` (dựng), `l03_kiem.py` (kiểm, bảng ảnh), `l03_vat_lieu_ue.py` (M_Lang, M_LangPho, bảng MI, bảng slot), `l03_kiem_hlsl.py`, `l03_xem_tron.py`.
- Nguồn CC0 và địa chỉ: `models/moi-truong/nguon/Village/NGUON.md`.

## Quy ước cần biết khi dùng

- 1 ô = 2 m. Thớ gỗ, ván, rơm chạy **dọc theo V**; hàng gạch, đá, ngói nằm ngang theo U, V tăng là lên phía nóc. Dầm nằm ngang phải xoay UV.
- BC.A là **độ cao**, không phải độ trong. Normal DirectX, không lật kênh G.
- GoChay, Ngoi, NgoiDa, lớp nứt của Vach là hình sinh bằng script, lấy vân từ ảnh CC0. Chín bộ còn lại chủ yếu từ ảnh chụp đã chỉnh màu.
- T_Masonry không dùng lại: ô của nó là 4 m, lệch quy ước 2 m của làng.

## Số đo (`kiem_texture.json`)

| Phép thử | Kết quả |
|---|---|
| Cỡ, kênh | 12/12 bộ đủ 3 tệp 2048 |
| Mối lặp: bước ở mép chia cho mức 99% của bước giữa các hàng bên trong | cao nhất 1,18 (Gach_N). Khoảng 1 nghĩa là mép không khác bên trong |
| Hướng normal so với độ cao, tương quan hai trục | dương ở cả 12 bộ (0,22 tới 0,87), đúng chiều DirectX. Thấp nhất là Sat vì độ cao và normal lấy từ hai nguồn |
| GoChay | màu trung bình tuyến tính 0,020; 0,019; 0,019: xám trung tính, không đỏ |
| Kim loại | chỉ Sat khác 0 (trung bình 0,18) |
| HLSL | 10 đoạn mã biên dịch được bằng dxc ps_6_0, ngoài Unreal |
| Texture mỗi vật liệu | 9, dùng sampler chung |
| MI | 13 MI, tham số khớp vật liệu gốc, đủ tệp texture |

## Ảnh

`bang_12_bo.jpg` (cầu 2 m và tấm 2 m), `can_60cm.jpg`, `lap_3x3.jpg`, `tron_chay_reu.jpg` (thử công thức: sang phải cháy, xuống dưới rêu). Bốn ảnh này tô sáng bằng numpy trên CPU vì lúc đó card đang bận đo; không phải ảnh Blender hay Unreal.

## Đưa vào Unreal

1. `b2_vat_lieu.py`: dán khối `LANG`, `m_lang`, `PHO`, `m_lang_pho`; thêm hai hàm vào danh sách trong `chinh()`.
2. `dvk_bang.py`: dán `BO_LANG`, `mi_lang`, `SLOT_LANG`; `MI.update(mi_lang())`, `SLOT['Village'].update(SLOT_LANG)`.
3. `cau_hinh.json`: `texture.nhom` thêm `"Village"`; `nanite.bat_nhom.Village` = true; `canh.khong_do_bong` thêm `"SM_Pho_"`.
4. Chạy b1, b2, b3.

## Chưa đạt, chưa chắc

- Lát 3x3 còn lộ nhịp ở GoDam (vết nứt tối, vết đục) và BunTro, DaLat nhẹ hơn. Dầm rộng 30 cm khó thấy; đừng dùng GoDam cho mảng tường lớn. Trong Unreal có thêm nhiễu thế giới và kênh A che bớt.
- Mặt mái phẳng, viên ngói chỉ nổi bằng normal; mép mái cần hình thật.
- Phần dễ hỏng nhất trong Unreal: `Parameters.SvPosition` và `View.StateFrameIndexMod8` ở cổng Opacity Mask của M_LangPho. Hỏng thì bỏ `Mem*hat`, mép vẫn tan theo viên đá.
- Rêu T_Moss trong ảnh thử hơi tươi; hạ `MossAmount` nếu lệch với thành.
- Chưa đo giá GPU của hai nút nhiễu.
