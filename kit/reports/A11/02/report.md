# A11 / 02 / 2026-12-23

- Trạng thái: xong. Đề xuất PASS. Hai tệp .spp do agent A03 làm, vì chỉ họ dùng Painter; số đo của họ ở ../03/report.md.
- Đầu vào: models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx (50ab3fc2, bản tam giác hóa của A06/03), SM_KiemVong.fbx, bộ bake trên E:\ (chỉ đọc). Blender 5.2 chạy nền.
- Đầu ra: bake_log.csv; models/nhan-vat/nguon/Armor/ArmorUpper_ao_chain_v2.png, ArmorLower_ao_v2.png, PK_ao_v2.png, rồi Cloth_ao_v2.png và ArmorUpper_ao_chain_v3.png (4096, để gắn vào Knight.spp).
- Quay lại bản trước: map AO cũ vẫn còn nguyên, không tệp nào bị đè.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Đủ mesh, map, kích thước, cách ghép | mọi mesh | 402 dòng: 66 mesh nhân vật và kiếm, 8 bộ | Đạt | bake_log.csv |
| AO đen (dưới 10/255) ở phần nhìn thấy, 36 góc | không có mảng đen sai | trước: khan_low 31,2%, mieng_vai_tay 3,7%, dress_low 1,3%; sau: cả ba 0%. Còn cao nhất là phan_V 3,5%, khe thật (AO tính lại 0,06) | Đạt | bake_log.csv cột nhin_thay_den_pct; script/nhin_thay_den.py |
| Mu tay, mũi giày hết đen trong UE | thấy khác trước và sau | **chưa chứng minh được**: AO vật liệu chưa có tác dụng trong UE, ORM cũ và mới cho ảnh như nhau | Chưa thử được | ../../A12/02/chung_cu/ao_khong_tac_dung.jpg |
| Sọc dọc ở môi trên, trong UE | không thấy ở camera cận | chỉ thấy nếp môi, không có sọc trên da phía trên; bốn hướng đèn | Đạt bằng mắt | moi_trong_ue.jpg |
| AO mới so kênh R của ORM đang dùng | gần trùng | lệch trung bình 0,25 đến 0,5, p99 tối đa 3 (thang 255), đo cho 5 map | Đạt | pipeline/a12/ao4k_ghep.py |
| AO mới có lan sang mesh khác | 0 pixel | 0 pixel ở cả 3 bộ | Đạt | như trên |
| Hướng nổi, hai đèn xiên | nổi đúng chiều | đúng ở 8 bộ; bóng đổi theo đèn, vết tối cố định chỉ ở kênh AO | Đạt bằng mắt | kiem_bo_1.jpg, kiem_bo_2.jpg |
| Normal so với high | bằng lúc bake | p95 cả bộ: Cloth 1,51 độ, ArmorLower 1,32 độ | Đạt | bake_log.csv, cột ghi_so |
| Knight.spp gắn AO mới, Sword.spp | có tệp | có cả hai (23:12 và 23:09). A03 đo bản xuất thử: BC, N, G, B của Knight lệch 0; R lệch trung bình 0,04 đến 0,20 trong đảo UV | Đạt, theo số đo của A03 | ../03/report.md |

## Cách ghép và giới hạn

- Bốn bộ giáp, vải, bạc và da: chủ dự án bake sẵn bằng Marmoset. Cặp low và high trong log do tôi tìm lại bằng khoảng cách hình học. Tên nhóm và cage trong tệp .tbscene không đọc được nên không ghi.
- AO của 7 mesh: Blender Cycles, ghép tay từng cặp, high lật lại mặt cho đúng chiều, cage 4 mm.
- Vải: khăn và váy chỉ có một lớp, hai mặt chung UV. Mặt úp vào trong tối là đúng, nhưng bóng đó bị in sang mặt hở. Chỗ gần đen nay lấy AO của mặt hở, sàn AO vải 0,35; ren và nếp giữ nguyên. Kênh R của Cloth đổi 22,3% pixel, lệch trung bình 18,3/255; của ArmorUpper đổi 0,09%; G và B đổi 0.
- Normal môi gốc có sọc dọc lan quá viền môi, thấy dưới đèn xiên trong Blender (kiem_bo_2.jpg). Giữ nguyên vì không thấy trong UE.
- Vân giáp xích: vân lặp, không bake từ high. Mắt: vẽ bằng script. Lông mi: UV một điểm, không có gì để bake.
- 22 mesh của bộ PK (xích, sao, móc) dùng map normal phẳng vì lưới đã có khối thật.
- ID: không bake vì mặt nạ sơn làm từ cụm hình học, đúng phương án thay thế của phiếu.
- Thử 512 px ở vai và dây xích: không làm. Dây xích không cần bake; vai dùng bản bake có sẵn đã kiểm ở 4096.

## Vấn đề còn lại

- Knight.spp cần gắn thêm Cloth_ao_v2.png và ArmorUpper_ao_chain_v3.png; đã báo người điều phối. Các bản dự phòng Knight_du_phong_* vẫn gắn AO cũ.
- Normal vải có 29 vết xước ngắn từ bản bake gốc (thấy ở hông váy trong kiem_bo_1.jpg). Xử lý ở A12/02.

## Bước kế

A12: sơn và đối chiếu trong UE.
