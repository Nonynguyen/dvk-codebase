# A06 / 02 / 2026-12-23

- Trạng thái: đề xuất PASS. Chưa đổi status.json. Thực hiện: Claude.
- Đầu vào: `models/nhan-vat/blender/Knight_Rig.blend`, `Knight_v004.blend`, `models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx`, `E:\Model\...\02_GEO\Bake` (chỉ đọc). Blender 5.2.2 chạy nền.
- Đã lưu: `models/nhan-vat/blender/Knight_v004_cuoi.blend`, bộ sưu tập LOW_v004_cuoi, 66 mesh `*_low`, 7 slot trùng tên với FBX. Script: `models/nhan-vat/script/a06_v004_cuoi.py`.
- Quay lại: Knight_v004.blend và Knight_Rig.blend còn nguyên, mã băm trước và sau trùng nhau.
- Tọa độ của file cuối theo hệ rig và FBX, không theo hệ v004. Độ dời nằm trong `scene['shift']`. Thuộc tính `sk_vert`, `sk_face` là chỉ số trong SK_NuHiepSi.

| Phép thử | Mong đợi | Thực tế | Kết quả | Bằng chứng |
|---|---|---|---|---|
| Số đỉnh, tam giác từng slot so với rig và FBX V3 | trùng | 86.078 đỉnh, 168.690 tam giác, 7/7 slot trùng; vị trí lệch tối đa 0,0003 mm | Đạt | so_dinh.csv |
| Mặt trùng, cạnh ngược, non-manifold, đỉnh rời | 0 | 0; có 8 mặt diện tích gần 0 | Đạt, có ghi chú | audit.json |
| UV trong 0–1 | trong khung | giap_gang_tay tràn 1,6 px ở 2K, như lần 01 | Chấp nhận | uv_slots.csv |
| Chồng UV ngoài ý muốn | 0 | giap_gang_tay 762 px, Head 182 px, giap_body với giap_canh_tay_02 83 px, giap_bao_ve_khuy_tay 25 px | Ngoại lệ, dưới 0,4% mỗi mesh | uv_chong.csv |
| Cặp low và high, lệch trung vị | dưới 3 mm | 0 đến 2,34 mm ở 62 dòng; 5 dòng không có cặp, đều không cần bake | Đạt | bake_pairs.csv |
| Texture đúng UV lưới cuối | không lệch viền, không vùng trống | giáp, vải: ngoài vùng đã bake 0 px, riêng khăn 4 px (không quá 1 px); xích ngoài 173–199 px nhưng vùng đó một màu | Đạt | texture_khop_uv.csv, texture_tren_luoi_cuoi.png |
| Hướng normal trên giáp so với high | như lưới đã bake | trung vị 0,4–2,6 độ, bằng lúc bake; riêng p95 của giap_body tăng 0,7 lên 3,3 độ và vong_co_001 tăng 1,0 lên 2,6 độ. Không tính giap_xich (map trống) và giap_canh_chim_ngoai (bản sao đã xoay 12 độ) | Đạt | texture_khop_uv.csv |
| Hướng normal trên khăn | như lưới đã bake | p95 12,8 độ, lúc bake 5,0 độ | Lệch, mắt khó thấy | khan_lech_huong.png, khan_A_B.png |
| Kênh AO | không đen cả mảng | 7 mesh đen gần 100% | Lỗi, thuộc A11 và A12 | ao_den.png |
| Checker | không méo rõ | mặt, vai, hông, giày đều; da xem theo UV | Đạt bằng mắt | checker_*.png |

Chưa kiểm: trong UE và Painter.

## Vì sao v004 cũ lệch

| Slot | Chênh tam giác | Lý do |
|---|---|---|
| ArmorUpper | +170 | `mieng_vai_tay` bị cắt thêm cạnh theo dải viền vàng 4,5 mm |
| Cloth | +576 | viền vàng: `armor_dress` +368, `dress` +208 |
| Head | +7.570 | Subsurf cấp 1: +6.478; hai lông mi: +1.092 |
| Body | +13.474 | Subsurf cấp 1: +14.298; xóa 412 mặt da khuất: -824 |
| ArmorLower, PK, Eye | 0 | không đổi |

- Khăn mới không gây lệch: v004 đã chứa đúng khăn 13.608 tam giác.
- Không có mesh miệng riêng, nên miệng không góp phần. `mieng_vai_tay` là miếng vải cổ tay.

## 10 tam giác của mieng_vai_tay_low
Đã phân định. Cách đo cũ lấy mặt gần nhất trong không gian, nên có chỗ bắt nhầm sang lớp vải đối diện. Tôi truy theo UV: cả 1.010 tam giác đều có đúng một mặt nguồn. Đo lại kiểu cũ với 4 điểm mỗi tam giác cũng ra đúng 10 cái. Lần 01 không lưu danh sách nên không so được từng cái.
- Mười tam giác này nằm trên các mặt nguồn 1, 2, 76, 77 và 101 của v004. UV đúng lớp, lệch vị trí 0,35–0,83 mm.
- Cả mesh lệch tối đa 0,85 mm. Danh sách: mieng_vai_tay_tam_giac.csv.

## giap_canh_chim_ngoai
- Dùng bake của `giap_canh_chim__trong` (high: `giap canh chim trong.fbx`). Map position ở vùng này khớp `trong` 2,2 mm và lệch `ngoai` 253 mm.
- Dùng như vậy là đúng: mỗi nửa của `ngoai` là bản sao cứng của một nửa `trong`, UV trùng 100%, hình lệch 0,00 mm.
- Số 53,7 mm ở lần 01 sai do trình đọc FBX bỏ qua pivot. High riêng `giap canh chim ngoai.fbx` cách 1,23 mm nhưng không nằm trong map.

## Sửa lại điều báo cáo 01 ghi chưa đúng
- PK: chỉ `hand_low`, `vong_tay_da`, `day_vai_deo_tay` có chi tiết bake. Xích, sao, móc khóa, ngọc, vòng cổ nằm ở vùng map phẳng, lưới tự mang hình.
- Khăn không giữ nguyên pháp tuyến cũ: lệch trung vị 3,1 độ, p95 14,5 độ.

## Mật độ texel (px/cm)
ArmorUpper 11,4; ArmorLower 8,6; Cloth 8,9 (đều ở 2K). Body 25,8 và Head 97,1 (4K). PK 110,9 (2K), Eye 122,6 (1K).

## Ngoại lệ UV
- Chồng có chủ đích: cánh chim, vòng tay, hoa văn mũi giày, mắt, xích, sao, móc khóa, Ornament.
- Chồng nhỏ ở giáp nằm trong UV gốc, đã bake và đã duyệt. Head tăng từ 3 lên 182 px do Subsurf.
- `armor_dress`: 272 tam giác ở mép dày có UV diện tích 0, có sẵn từ gốc. Lông mi: toàn bộ UV dồn một điểm, có chủ đích.
- Khe giữa các đảo có chỗ dưới 16 px ở ArmorUpper, ArmorLower, PK và Body. Giữ nguyên vì đổi UV là phải bake và sơn lại.

## Vấn đề còn lại
1. **AO đen (A11, A12).** Đen gần 100%: `giap_mu_ban_tay_001` đến `004`, `giap_mui_chan1`, `phan_V`, `vong_tay_da`. Đen 38–49%: `giap_canh_tay_01`, `giap_chan`, `giap_co_chan`, `than_cao_got`, `khan`. Lỗi có sẵn trong map AO gốc. Vật liệu UE nối kênh này vào Ambient Occlusion, nên các mảng này có thể tối ở vùng bóng. Các ảnh duyệt trong Blender không dùng AO nên chưa lộ.
   - Cần bake lại riêng AO cho 7 mesh đen hẳn, hoặc đặt mức sàn AO trong vật liệu UE. Không cần bake lại normal hay sơn lại màu. Chờ chủ dự án chọn vì giáp đã duyệt.
2. **Khăn, không bắt buộc.** Gán pháp tuyến của khăn cũ cho khăn mới thì p95 giảm từ 12,8 còn 5,9 độ, không cần bake, số đỉnh và trọng số không đổi. Phải xuất lại FBX.
3. **Cách chia tam giác chưa khóa (A09, A10).** FBX V3 còn 83.470 tứ giác. Hai cách chia lệch nhau tối đa 17 mm ở Cloth, 5,6 mm ở ArmorUpper. Nên bật tam giác hóa khi xuất FBX lần tới.
4. Sau khi cắt viền, `dress` có 130 tam giác lệch trên 0,5 mm (tối đa 6,0 mm), `armor_dress` 14 (tối đa 6,8 mm). Nhìn ảnh chưa thấy lỗi.
5. `giap_canh_tay_02` thấp hơn vị trí lúc bake 5,9 mm. Chủ dự án đã xác nhận vị trí hiện tại, không đổi.

## Bước kế
Duyệt A06, rồi A08. Từ nay mở Knight_v004_cuoi.blend thay Knight_v004.blend. Nếu lưới rig đổi, chạy lại a06_v004_cuoi.py với tên file ra mới.
Script đo ở `script/`, dùng để tham khảo: chúng đọc tệp trung gian ở thư mục tạm.
