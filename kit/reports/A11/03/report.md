# A11 / 03 / 2026-12-23

- Phạm vi: hai tệp .spp mà `../02/report.md` còn chờ. Đề xuất: **đủ phần Painter để chốt A11**. Chưa sửa `status.json`. Agent Claude thực hiện, Painter 9.1.1.
- Không tệp nào trong `models/nhan-vat/textures/Knight` hay `models/kiem/textures/Sword` bị đổi (Knight kiểm bằng hash sau khi lưu).

## Knight.spp

- `models/nhan-vat/painter/Knight.spp`, đã lưu hai lượt với map AO mới, SHA-256 hiện tại `f4bade5e...`. Dự phòng trước lượt 1: `Knight_du_phong_20261223_225514.spp` (`7b97acf5...`); trước lượt 2: `Knight_du_phong_20261223_232943.spp` (`0b6d26c6...`), cùng thư mục.
- Texture Set: Cloth, ArmorUpper, PK, ArmorLower. Số lớp mỗi bộ không đổi: 12, 13, 8, 12.
- Map AO đang gắn, từ `models/nhan-vat/nguon/Armor`: `Cloth_ao_v2.png`, `ArmorUpper_ao_chain_v3.png` (lượt 2), `ArmorLower_ao_v2.png`, `PK_ao_v2.png` (lượt 1). Mọi map khác giữ nguyên.
- **Bản hậu kỳ của Cloth (A12, `pipeline/a12/va_vai.py`) không nằm trong .spp này.** Nó đổi màu vải trong BC, và vá 29 vết trong cả N lẫn ORM. Xuất lại Cloth từ `Knight.spp` thì phải chạy lại hậu kỳ, nếu không sẽ mất.
- Tệp đang mở trong Painter, không có gì chưa lưu.

## Sword.spp

- `models/kiem/painter/Sword.spp`, Texture Set `Sword`, 2048, normal DirectX.
- **Texture gốc làm bằng script** (`a07_03_bake.py`, `a07_04_texture.py`). Tệp .spp dựng lại từ các ảnh đó để chỉnh về sau, không phải nguồn đã tạo ra chúng.
- Lớp: "Nen tu script" chứa màu, nhám và kim loại; "Thep va bac" và "Vang co" cùng ảnh, có mask tách theo sắc màu.
- Mesh map: Normal và AO lấy từ `T_Sword_N` và kênh R của `T_Sword_ORM` (2048, bake Cycles). Curvature, World Space Normal, Position bake mới trong Painter ở 1024.
- Bake Painter: ghép By Mesh Name, `_low` với `_high`, khoảng chiếu trước 0,004 và sau 0,006 theo cỡ lưới. Lưới cao rút còn 1,44 triệu tam giác, bằng một phần tư bản gốc.

## Phép thử

Các dòng Knight dưới đây là lượt 1; lượt 2 ở mục sau.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Knight: BC, N, kênh G và B của ORM | không đổi | lệch 0 ở cả 4 bộ | Đạt | `so_knight.csv` |
| Knight: kênh R trong đảo UV | gần bản đang dùng | lệch trung bình 0,10 / 0,20 / 0,04 (ArmorUpper / ArmorLower / PK), thang 255 | Đạt | `so_knight_trong_dao_uv.json` |
| Knight: điểm lệch R trên 20 | rất ít | dưới 0,1% diện tích trong đảo UV; phần lớn nằm ở viền loang ngoài đảo | Đạt | như trên |
| Knight: R của Cloth (lượt 1) | không đổi | lệch 0 | Đạt | `so_knight.csv` |
| Sword: BC và ORM xuất từ .spp | trùng bản đang dùng | lệch 0 trong đảo UV, bỏ 2 px mép | Đạt | `so_kiem_painter.json` |
| Sword: N | trùng | khớp trong 2/255, trừ 0,13% điểm có normal quay ra sau, Painter kẹp về mặt phẳng | Đạt | như trên |
| Sword: đủ 5 map 1K | Normal, WSN, AO, Curvature, Position | đủ, bake xong không lỗi | Đạt | `bake_log_kiem_painter.csv`, `bake_kiem_5_map.png` |

- Normal Painter 1K so với bản Cycles đang dùng: lệch giữa 0,9 độ, p90 9,9 độ, p99 39 độ. Khác nhau về độ phân giải, lưới cao và khoảng chiếu nên tôi giữ bản Cycles đã duyệt.
- Vùng đen trong AO bake của Painter nằm ở phần cán và mặt ghép bị bộ phận khác che. Bản AO này chỉ để tham khảo, không gắn vào .spp.

## Lượt 2 của Knight.spp: AO mới cho Cloth và ArmorUpper

So bản xuất thử với ORM chờ nhập của agent A11 (`T_Cloth_ORM.png`, `T_ArmorUpper_ORM.png`, lúc 23:28) và với `models/nhan-vat/textures/Knight`.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| BC, N cả 4 bộ so bản đang dùng | lệch 0 | lệch 0 | Đạt | `so_knight_luot2.csv` |
| G, B của ORM cả 4 bộ so bản đang dùng | lệch 0 | lệch 0 | Đạt | như trên |
| ArmorUpper: G, B so ORM chờ nhập | lệch 0 | lệch 0 | Đạt | như trên |
| Cloth: G, B so ORM chờ nhập | lệch 0 | G tối đa 24, B tối đa 2 | **Không bằng 0**, đã rõ nguyên nhân | `cloth_orm_lech_theo_vet.json` |
| R trong đảo UV so ORM chờ nhập | gần trùng | trung bình 0,18 (Cloth), 0,10 (ArmorUpper); p99 là 2 | Đạt | `so_knight_luot2.csv` |

- Lệch G, B của Cloth nằm trọn trong 29 vết mà hậu kỳ A12 đã vá; ngoài các vết đó lệch 0. ORM chờ nhập làm từ bản hậu kỳ nên mang theo phần vá này. Việc thay AO không gây ra lệch đó, nên tôi vẫn lưu.
- Trước khi gắn map, Painter không có thay đổi chưa lưu. Ngay trước khi lưu, tôi xuất lại và 12 ảnh trùng hash với bản vừa so.
- Script: `pipeline/a11/knight_ao_2.py`, `pipeline/a11/so_knight_2.py`.

## Vấn đề còn lại

- Lúc 23:09:55 script của tôi ghi đè `../02/bake_log.csv` của agent A11 do trùng tên. Đã dựng lại bằng chính script của họ; họ so và xác nhận trùng từng byte. Log của tôi nay nằm trong thư mục này.
- Chưa thử bake 512 px ở vai và dây xích trong Painter; lý do ghi ở `../02/report.md`.
- Texture cuối của Cloth phải lấy từ bản hậu kỳ A12, không lấy thẳng từ `Knight.spp` (xem mục Knight.spp).

## Chạy lại

`pipeline/a20/1_luoi.py` (kiem), `pipeline/a20/2_spp.py Sword tao`, `pipeline/a11/kiem_bake.py`, `pipeline/a11/so_kiem.py`; Knight: `pipeline/a11/knight_ao.py`, `pipeline/a11/so_knight.py`.
