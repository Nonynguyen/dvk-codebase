# A06 / 01 / 2026-12-23

- Trạng thái: ACTIVE. Phần giáp, vải, bạc xong. Da và mắt chờ A12. Thực hiện: Claude.
- Bản đầu vào: `models/nhan-vat/blender/Knight_v003.blend`, `E:\...\02_GEO\Bake` (chỉ đọc). Blender 5.2.2 chạy nền.
- Đã lưu: `models/nhan-vat/blender/Knight_v004.blend` (bộ sưu tập LOW_v004). Quay lại: mở Knight_v003.
- Thay đổi: mỗi mesh giáp/vải/bạc một material; `giap_canh_tay_02` đặt ở z=0,9466; thêm bản đối xứng của hoa văn mũi giày cho chân kia; chỉ giữ một lớp UV tên UVMap.

| Phép thử | Mong đợi | Thực tế | Kết quả | Bằng chứng |
|---|---|---|---|---|
| Mặt trùng, cạnh đảo, non-manifold (63 mesh) | 0 | 0 | Đạt | audit.json |
| UV khớp lưới đã bake | 100% | 100% với mọi mesh giáp/vải/bạc trừ xích (không so) | Đạt | uv_verify.json |
| Cặp low và high, lệch bề mặt trung vị | < 3 mm | 0,00 đến 1,43 mm | Đạt, 1 ngoại lệ | bake_pairs.csv |
| UV trong khung 0–1 | trong khung | giap_gang_tay vượt 0,0008 (khoảng 1,6 px ở 2K) | Chấp nhận | uv_slots.csv |
| Ô vuông UV | không méo rõ | nhìn mặt, vai, váy, giày: đều | Đạt bằng mắt | checker.png |

## Khăn chia nhỏ
Khăn cũ gãy mặt tam giác khi có bóng đổ (cạnh khoảng 40 mm, giữa mặt lệch high tới 10,7 mm). Thay bằng `Khan_v2.blend`: 1.512 lên 13.608 tam giác, kéo về mặt high, giữ UV và pháp tuyến cũ. Mặt tự cắt tăng từ 6 lên 26 cặp, ở nếp gập, chưa thấy lỗi khi nhìn. Bằng chứng: ../../A11/01/khan_4_kieu.png. Bảng cặp và uv_verify đo trên khăn cũ.

## Ngoại lệ
- `giap_canh_chim_ngoai`: high gần nhất lệch 53,7 mm, không xác nhận được cặp. Dùng bake có sẵn, xem bằng mắt.
- `giap_xich`: vân xích tạo bằng script `a11_chain_normal.py`, không dùng bake.
- 11 dây xích chung UV có chủ đích; không đo cặp trong FBX gốc.
- `body_low1`, `eyes`: UV khác bản low đã bake, A12 kiểm riêng.

## Vấn đề còn lại
- Đối chiếu bản rig ngày 2026-12-23 19:00 (SK_NuHiepSi.fbx, 86.232 đỉnh, 169.170 tam giác) với Knight_v004: PK 84.278, ArmorLower 15.160, Eye 1.520 tam giác trùng số. Tên slot khớp khi bỏ tiền tố M_.
- Cloth nhiều hơn 576 và ArmorUpper nhiều hơn 170 tam giác vì a09_weights.py cắt thêm cạnh ở armor_dress_low, dress_low, mieng_vai_tay_low. Diện tích UV không đổi (0,564588 và 0,381498). So theo vị trí 3D: 69 tam giác Cloth lệch quá 0,5 mm hoặc 1 px (tối đa 3,7 mm, 3,2 px ở 2K). 10 tam giác mieng_vai_tay_low chưa phân định được vì hai lớp vải sát nhau. Nhìn trên FBX có texture không thấy lỗi: ../../A09/01/fbx_co_texture.png.
- Head, Body khác số vì dùng Body_under.blend (Subsurf 1), có thêm lông mi và xóa mặt da khuất.
- A09 còn chỉnh mặt da khuất. Khi bản rig chốt thì ghi số đỉnh cuối vào đây rồi mới đóng A06.

## Bước kế
A11 đang sơn trên lưới này. Khi A09 và A12 xong: đối chiếu số đỉnh, tên slot rồi chốt A06.
