# A20 / 02 / 2026-12-23

- Phạm vi: các tệp .spp môi trường còn thiếu. Ảnh gần và xa, phép đổi rêu ở cổng thuộc agent môi trường (`pipeline/ue_final/ket_qua/kh_a20.json`), nên thẻ A20 **chưa đủ để chốt** chỉ với báo cáo này.
- Chưa sửa `status.json`. Không đè texture đang dùng: bản xuất thử ở `models/chung/painter/xuat_thu`.
- Agent Claude thực hiện, Painter 9.1.1, PBR Metallic Roughness, normal DirectX.

**Texture gốc làm bằng script từ nguồn CC0. Các .spp này dựng lại từ texture đó để chỉnh về sau, không phải nguồn đã tạo ra chúng.**

| Tệp trong `models/chung/painter` | Texture Set | Lưới |
|---|---|---|
| `Env_Da.spp` | Rock, Masonry, CastleTrim, Moss | tấm phẳng UV 0 đến 1 |
| `Env_Dat.spp` | GroundForest, GroundGrass, GroundShore, Mud | tấm phẳng |
| `Env_Go.spp` | Bark | tấm phẳng |
| `Env_Co.spp` | Grass, Leaves, LeavesBG, Ivy | tấm phẳng, kèm cỏ, dương xỉ và dây leo thật |
| `Env_KimLoai.spp` | FieldWeapons | tấm phẳng, kèm năm vũ khí thật |

- Mỗi bộ có một Fill Layer "Nen tu script" với từng kênh là một ảnh riêng: màu, nhám, kim loại, normal, AO, thêm alpha nếu có. `Env_KimLoai` có thêm lớp "Thep tran", mask lấy từ kênh kim loại, để chỉnh thép tách khỏi gỉ và gỗ.
- Tên Texture Set trùng tên texture nên xuất ra đúng `T_<Set>_BC, _N, _ORM`.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| BC, 14 bộ | trùng bản đang dùng | lệch 0, kể cả alpha | Đạt | `so_pixel.csv` |
| ORM, 14 bộ | trùng | lệch 0 | Đạt | như trên |
| N, 14 bộ | gần trùng | trung bình tối đa 0,22; lớn nhất 1/255, riêng Moss 3/255 | Đạt | như trên |
| Tên, kích thước và chế độ màu | giữ nguyên | đúng 42/42 ảnh | Đạt | như trên |

## Vấn đề còn lại

- Lớp có mask trong `Env_KimLoai` không được mang Normal và AO: Painter cộng dồn normal và nhân đôi AO. Lần dựng đầu bị lỗi này, đã dựng lại.
- Rêu nằm thành bộ Moss riêng và được trộn trong UE. Các .spp không có mask bẩn, rêu và nước tách lớp như bước 2 của phiếu.
- Các ảnh nguồn của lớp nằm trong .spp. `models/chung/painter/kenh`, `luoi` và `xuat_thu` chỉ cần khi dựng lại.

## Chạy lại

`pipeline/a20/3_kenh.py tach`, `pipeline/a20/1_luoi.py` (moi_truong), `pipeline/a20/2_spp.py <spp> tao`, `pipeline/a20/3_kenh.py so <csv>`.
