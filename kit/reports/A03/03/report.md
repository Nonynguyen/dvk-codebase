# A03 / 03 / 2026-12-23

- Trạng thái đề xuất: **PASS**. Người điều phối chốt; chưa sửa `status.json`. Agent Claude thực hiện.
- Lần này thay ảnh thay thế của lần 02 bằng ảnh do Painter xuất thật. Phần hình học (khối 1 m, tường, giáp vai) giữ nguyên kết quả ở `../02/report.md`.
- Công cụ: Painter 9.1.1 qua `pipeline/sp91.py`, UnrealEditor-Cmd 5.9.
- An toàn: trước khi làm, `Knight.spp` có `dirty = False`, tệp trên đĩa mới lúc 22:54:29. Dự phòng: `models/nhan-vat/painter/Knight_du_phong_20261223_225514.spp`, trùng SHA-256 `7b97acf5...`. Sau khi mở lại, `Knight.spp` vẫn đúng hash đó, đủ lớp, không có gì chưa lưu.

## Đã tạo

- `models/chung/painter/Test.spp`: PBR Metallic Roughness, normal DirectX, 1024, từ `SM_Test_Tuong.fbx`. Lớp: Thep, Vet noi (Height 0,5), Dai son. Tệp đang ở bản nhám 0,75.
- Hai bộ xuất giữ ở `models/moi-truong/nguon/Test/painter_025` và `painter_075`. Bản đang nằm ở `models/moi-truong/textures/Test` là 0,75.
- `/Game/DVK/Test/T_Test_BC, _N, _ORM` nhập lại cùng đường dẫn; `MI_Test` không đổi.

## Phép thử

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Khối 1 m trong UE | 100 ± 1 cm | 100,0 cm mỗi cạnh, mặt trước và đỉnh đúng | Đạt | `../02/log/ue_buoc1.json`, `../02/khoi_truoc_dinh.png` |
| Kênh G dải sơn, hai lần xuất | 0,25 rồi 0,75 | 0,251 rồi 0,749; thép giữ 0,380 | Đạt | `kenh_025.json`, `kenh_075.json` |
| Kênh R và B | AO; kim loại 0 ở sơn, 1 ở thép | AO 1,0 (lưới phẳng, không bake AO); 0,0 và 1,0 | Đạt | như trên |
| Normal | DirectX, vết nổi lồi | mép trên đinh G 105, mép dưới 149; trong UE cạnh trên chữ F sáng, cạnh dưới tối dưới đèn từ trên | Đạt | như trên, `nham_025.png` |
| Hai lần xuất chỉ khác ORM | BC, N không đổi | BC và N trùng hash | Đạt | `log/ue_buoc4.json` |
| Đổi phản xạ, cùng góc máy | chỉ dải sơn đổi | chênh sáng tối trong dải 183 xuống 23 (thang 255); ngoài dải lệch trung bình 0,002 | Đạt | `nham_025.png`, `nham_075.png`, `so_sanh.png`, `so_sanh_anh.json` |
| Không sinh texture trùng | số lượng không đổi | xem dưới | Đạt | `log/ue_buoc4.json` |

| Thời điểm | Tổng trong Test | Texture2D trong Test | Texture2D toàn /Game/DVK |
|---|---|---|---|
| Trước | 15 | 3 | 93 |
| Sau lần xuất 0,25 | 15 | 3 | 93 |
| Sau lần xuất 0,75 | 15 | 3 | 93 |

Danh sách đường dẫn ở ba thời điểm giống hệt nhau. sRGB, kiểu nén và kênh xanh vẫn đúng sau khi nhập lại.

## Nhập lại: THỦ CÔNG, đủ theo phiếu

Phiếu A03 không bắt buộc Auto Reimport. Mục "Khi không đạt" cho phép nhập lại thủ công cùng đường dẫn và ghi giới hạn; mục "Điều kiện đạt" chỉ đòi ghi rõ cách nào.

- Cách làm: Painter xuất đè cùng tên PNG, rồi `AssetImportTask` với cùng tệp nguồn, thư mục, tên đích, `replace_existing` bật. Hàm `nhap()` trong `pipeline/ue_final/dvk_ue.py`.
- Giới hạn: UE không tạo bộ Auto Reimport khi chạy `-unattended` (`UnrealEdEngine.cpp`). Khi bỏ cờ này, bộ theo dõi không nhận thư mục khai qua ini, chưa rõ vì sao. Chưa thử trong editor có cửa sổ.

## Vấn đề còn lại

- `models/moi-truong/fbx/Test/armor_upper_low.fbx` có vẻ nhỏ hơn cỡ thật khoảng 10 lần. Không dùng làm mẫu tỷ lệ; đã có `SM_Test_Giap.fbx`.

## Bước kế

A07. Đổi thông số xuất FBX, preset Painter hoặc bật Interchange FBX thì chạy lại `pipeline/a03/chay_ue.sh 1` rồi `4`.
