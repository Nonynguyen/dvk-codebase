# Lần sửa 4 (23-12-2026, khuya): chuỗi 5 đòn, bản 3

File: models/nhan-vat/fbx/Hair_xuong/Anim_v3_dot3 (AS_Combo1 đến 5, READY.txt). khung_noi: 15, 15, 14, 13, 26. Đo mọi khung, chưa thử trong UE.

| Clip | Cắt giày / da, cặp mặt tối đa | Giật váy / khăn ở chỗ nối vào, cm/khung² (bản 1 → nay) | Da lọt, đỉnh | Xích lưng hụt, mm | Tóc với cổ áo / da đầu, mm |
|---|---|---|---|---|---|
| Combo1 | 0 / 0 | nối từ Idle | 4 | 27 | 1,7 / 3,2 |
| Combo2 | 0 / 16 | 15 / 8 → 7 / 13 | 4 | 58 | 1,6 / 4,4 |
| Combo3 | 0 / 17 | 41 / 26 → 11 / 16 | 2 | 52 | 1,6 / 4,6 |
| Combo4 | 0 / 11 | 21 / 28 → 16 / 11 | 3 | 35 | 1,6 / 4,7 |
| Combo5 | 0 / 32 | 96 / 86 → 32 / 40; đỉnh trong clip 61 (khăn, khung 3) | 4 | 34 | 1,6 / 3,5 |

- AS_IdleToPlant, AS_PlantToIdle làm lại theo nguồn SUA 2: cắt 0 / 0, giật tối đa 3,7, xích hụt 28 mm.
- SlashHeavy và Jump: chạy lại bằng mã mới không tốt hơn nên giữ bản cũ. Chỗ còn cắt nằm ở cạp váy và nếp gấp háng (cao 0,74-1,18 m lúc nghỉ), chủ yếu do pelvis và skirt_fr_01 giữ. Dáng tĩnh ở từng khung cũng cắt như vậy, nên muốn hết phải sửa trọng số cạp váy trong SK_NuHiepSi. Ảnh v3_can_quy_va_lay_da.png.
- Ảnh: v3_dot3_combo2_4_ban2.png, v3_dot3_combo5_ban3.png.

# Lần sửa 3 (23-12-2026, 22:10): va chạm tóc, SK_Hair, 12 clip v3

File: models/nhan-vat/fbx/Hair_xuong/Anim_v3 (6 clip), Anim_v3_dot2 (6 clip), SK_Hair.fbx và LOD1, LOD2. Đo mọi khung; riêng vải, xích, da lọt của Idle (31 khung) và IdlePlant (36 khung) lấy mẫu. Chưa thử trong UE.

| Clip | Vải cắt giày / da, cặp mặt tối đa | Giật tối đa, cm/khung² | Da lọt thấy được, đỉnh | Xích lưng hụt thêm, mm | Kết quả |
|---|---|---|---|---|---|
| Idle | 0 / 0 | 0,5 | 0 | 16 | Đạt |
| Walk | 0 / 0 | 4,5 | 0 | 23 | Đạt |
| Run | 0 / 0 | 4,5 | 2 | 25 | Đạt |
| IdleToWalk | 0 / 0 | 1,9 | 0 | 22 | Đạt |
| WalkToIdle | 0 / 0 | 5,6 | 0 | 22 | Đạt |
| Slash | 0 / 0 | 8,2 | 4 | 19; chìm 7,8 mm khung 25 | Dùng được |
| SlashMove | 0 / 0 | 7,2 | 3 | 24 | Dùng được |
| IdlePlant, IdleToPlant, PlantToIdle | 0 / 0 | tối đa 3,5 | tối đa 2 | 17-23 | Đạt |
| Jump | 0 / 89 (8 khung) | 17,5 (khung 14) | 2 | 105 (khung 39) | Còn lỗi |
| SlashHeavy | 52 / 97 (khung 41-51 lúc quỳ) | 19 (khung 51) | 6 | 66 (khung 41) | Chưa đạt |

- Nối clip 0,0 mm; nhập lại đủ 142 xương, lệch dưới 0,04 mm.
- Lọn tóc: đợt 1 lún 0-0,3 mm (trước sửa: 24 mm ở Run). Tóc gáy Jump đo được 10,8 mm vào cổ áo ở khung 35, ảnh khung đó không thấy tóc xuyên ra, chưa rõ nguyên nhân.
- SK_Hair: 16.198 / 10.611 / 5.501 đỉnh, vị trí, UV và màu không đổi. Knight_Full.blend vẫn dùng trọng số tóc cũ.
- Lệnh chạy cả thư mục: a09_clips.py. Đã thêm nối chuỗi đòn theo khung_noi; mới thử trên AS_Slash cắt đôi, chưa có clip combo thật.
- Ảnh: v3_toc_truoc_sau.png, v3_dot2_SlashHeavy.png, v3_dot2_Jump.png.

# A09 / 01 / 23-12-2026

- Trạng thái: xong phần Blender, chưa thử trong UE. Thực hiện: track rig.
- Đầu vào: Knight_v003.blend (LOW), Khan_v2.blend, Body_under.blend, Knight_Eyelash.blend, hair_bones.json, 6 clip A10. Blender 5.2 nền.
- Đầu ra: models/nhan-vat/blender/Knight_Rig.blend, models/nhan-vat/fbx/ (SK_NuHiepSi.fbx, Anim/, gold_trim_faces.json, kiem_xuat.json, READY.txt). Script: a08_rig, a09_weights, a09_hide, a09_secondary, a09_test, a09_export. Quay lại bản trước: models/ban-tho/xuat/Character (v3).

| Phép thử | Mong đợi | Thực tế | Kết quả | Bằng chứng |
|---|---|---|---|---|
| 74 xương cũ so FBX v3 | không đổi | lệch tối đa 0,00002 cm, cha con giống | Đạt | kiem_xuat.json |
| Trọng số | tối đa 4, tổng 1 | 4; 1,0; không đỉnh trống | Đạt | weights.csv |
| Thứ tự đỉnh, UV, pháp tuyến sau nhập lại | giữ | UV lệch 0; pháp tuyến lệch tối đa 0,01 | Đạt | kiem_xuat.json |
| Đỉnh vải trong chân, 6 clip A10, MỌI khung (343) | 0 | 2 khung còn 1 đỉnh: Slash khung 12 sâu 2,5 mm, WalkToIdle khung 1 sâu 1,3 mm. v3 đo mẫu 12-13 khung: 20-47 đỉnh, sâu 31-66 mm | Gần đạt | so_do/moi_khung.json |
| Cặp mặt vải và chân cắt nhau, mọi khung | 0 | Idle 0; IdleToWalk 0; Walk tối đa 28 (9/27 khung); Run 17 (11/21); Slash 14 (7/46); WalkToIdle 79 (4/19). | Chưa đạt | so_do/moi_khung.json |
| Vải dưới sàn, mọi khung | 0 | 1 đỉnh ở WalkToIdle khung 1, các khung khác 0 | Gần đạt | so_do/moi_khung.json |
| Kiếm chạm vải (1,2 cm) | 0 | 0 ở các khung đo | Đạt | so_do/kq_*.json |
| Da ngoài giáp, % đỉnh da, tệ nhất | thấp hơn v3 | Idle 0; Walk 0,04; Run 0,24; Slash 1,09 (v3: 0,16; 0; 0,03; 0,67) | Chưa đạt | so_do, can_clip_A10.png |
| Gối nâng cao cực hạn | vải không trong chân | 89 đỉnh, sâu 19 mm (v3: 106, 98 mm) | Chưa đạt | tu_the_v3_va_moi.png |
| Vòng lặp | khép kín | lệch 0 | Đạt | so_do/kq_*.json |
| Nối clip chuyển tiếp | trùng dáng | 0,0 mm | Đạt | |
| Slash nối Idle | trùng dáng | lệch 85 mm ở đầu nhân vật, có sẵn trong FBX A10 (đầu quay khác 17 độ) | Lỗi nguồn | |

## Vùng chỉnh tay
Mép giáp dưới nách phải, da dưới áo ngực, eo váy giáp, mông dưới váy (bám pelvis), giáp ống chân trên khớp gối (calf_half), cẳng tay phải (cứng theo lowerarm_twist_01_r), ba dải ngang của khăn, đinh treo xích lưng.

## Vấn đề còn lại
- Chưa nhập vào UE.
- Vải với chân và sàn đo mọi khung; da với giáp, kiếm với vải chỉ đo mẫu 12-13 khung mỗi clip.
- Slash khung 22 nhìn từ bên trái: dây xích ngắn sau vai trái vểnh ra ngoài lưng (can_clip_A10.png, ô b).
- Gối nâng cao: vạt trước phải phồng to. Khuỷu gập 120 độ còn 77% thể tích (v3 76%); vai khi gập khuỷu 90% (v3 93%, kém hơn).
- Ảnh tu_the_v3_va_moi.png và số đo tư thế lấy từ bản xóa 244 mặt da; bản giao chỉ xóa 172 mặt (tập con), trọng số không đổi.
- Ảnh can_hong_khi_chay, can_nguc_vai_khi_chem, can_mat_long_mi dùng clip v3.
- Trọng số khăn tính thẳng theo vị trí, không nội suy từ khăn cũ như yêu cầu: chênh giữa hai đỉnh kề tối đa 0,208 (nội suy 0,305).
- Tỷ lệ da ngoài giáp không so được tuyệt đối với v3: lưới da mới dày gấp 4 và v3 đã ép da khác cách. Các điểm nằm dưới giáp vai, mép lỗ tay và khoeo.
- Vải, xích có thể giật nhẹ: gia tốc lớn nhất 9,2 cm/khung² (Walk), 11,5 (Slash), 11,2 (WalkToIdle). Tại mối lặp của Run là 9,25, cao hơn trong clip (8,2): cần nhìn khi phát lặp.
- Slash: xích bên hông trái văng gần ngang ở đoạn vung và đoạn thu kiếm (clip_A10_di_chay_chem.png, hàng 5).

## Bước kế
Nhập SK_NuHiepSi và Anim/ vào UE, kiểm pháp tuyến, tỷ lệ, xương dịch vị trí. Khi A10 sửa Slash thì chạy lại a09_secondary.py cho clip đó.

---
# Lần sửa 2 (23-12-2026, tối): bản THỬ ở models/nhan-vat/fbx/Hair_xuong/

Nguồn clip: anims/kiem/fbx/goc/v2_cmu (8 clip khớp nhau). Bộ v3 của A10 đang thay dở nên không trộn. Bản đã nhận trước đó (models/nhan-vat/fbx/SK_NuHiepSi.fbx, Anim/) giữ nguyên; Knight_Rig.blend và a09_body_hidden.json đã là bản mới.

| Phép thử (mọi khung; riêng Idle lấy 1/6 khung cho xích và mặt cắt) | Trước | Sau | Kết quả |
|---|---|---|---|
| Góc xích hông so phương rủ, tối đa | 112 độ (Slash) | 35 độ | Đạt |
| Xích lưng dài rời thêm so với lúc nghỉ, tối đa | 198 mm | 30 mm (Slash khung 5); các clip khác 17-29 | Gần đạt (yêu cầu khoảng 20) |
| Vòng xích ngắn rời thêm, tối đa | 83 mm | 20 mm | Đạt |
| Xích chìm vào thân, tối đa | 17 mm (đo giữa chừng) | 9 mm SlashMove khung 6; xích cổ 7 mm; còn lại dưới 5 | Còn lỗi nhỏ |
| Cặp mặt vải và giày cắt nhau | 79 / 28 / 17 / 14 (WalkToIdle / Walk / Run / Slash) | 0 ở cả 8 clip | Đạt |
| Đỉnh vải trong chân, dưới sàn | 1 / 1 | 0 | Đạt |
| Giật váy tại mối lặp Run (cm/khung²) | 9,3 | 6,5; cao nhất trong clip 6,9 | Đạt, cần nhìn khi phát |
| Da lọt giáp camera thấy được, đỉnh, khung tệ nhất | Slash 19, chuyển tiếp 3, Walk và Run 0 | Slash 9 (0,07%), SlashMove 4, chuyển tiếp 2, Walk/Run/Idle 0 | Gần đạt |
| Mặt da xóa / mặt xóa có lúc camera thấy | 172 / chưa đo | 412 / 0 (138 khung, 54 hướng) | Đạt |
| Nhập lại FBX, nối clip | | lệch đỉnh dưới 0,02 mm; UV 0; mọi mối nối 0,0 mm | Đạt |

Da thấy được: đỉnh da vốn bị giáp che lúc nghỉ, nằm ngoài giáp và có ít nhất 1 trong 54 hướng camera nhìn tới. Không tính 13-31 đỉnh nơi mép trong giáp vai chìm vào vùng da vốn hở ở đỉnh vai phải.

Còn lại:
- LỖI NGUỒN AS_Slash (v2): bắp tay phải xoắn quanh trục tới 180 độ so với xương đòn ở khung 9-10, còn khoảng -105 độ ở khung 30-39. Áo xích xoắn như vỏ kẹo ở khung 8-12, trọng số không sửa được. SlashMove chỉ 63 độ.
- Khe da mảnh ở nách phải, Slash khung 22.
- Gối nâng cao cực hạn: bỏ qua theo yêu cầu.
- Chưa thử trong UE. Script đã chạy thử được trên Walk và Run v3 mới (0 cặp cắt nhau).
- Ảnh v2_xich_nhieu_goc.png chụp ở vòng chạy ngay trước bản cuối (chỉ khác số lần nhấc xích). v2_truoc_sau.png là bản cuối; hàng 3-4 tô đỏ da để dễ thấy.
