# A06 / 03 / 2026-12-23

- Trạng thái: hai việc bổ sung của lần 02 đã xong phần Blender. Agent A06 thực hiện. Không đổi status.json.
- Đầu vào: models/nhan-vat/blender/Knight_Rig.blend (4f5ef3f5), Knight_v004_cuoi.blend (304c52db), models/nhan-vat/fbx/V3, models/nhan-vat/textures/Knight, bộ bake trên E:\ (chỉ đọc). Blender 5.2, chạy nền.
- Đầu ra mới:
  - models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx (sha256 50ab3fc2)
  - models/nhan-vat/textures/ORM_ao_moi/T_ArmorUpper_ORM.png, T_ArmorLower_ORM.png, T_PK_ORM.png. Không có T_Cloth_ORM vì Cloth không cần sửa.
- Quay lại bản trước: không cần làm gì, các tệp đang dùng không bị đè.

## A. AO

Nguyên nhân: 7 mesh high có mặt quay ngược vào trong (85 đến 100% mặt ngược hướng low; 4 high đối chứng chỉ ngược 0,4 đến 14%). Tia AO bắn vào ruột mesh nên ra đen. Bake lại nguyên trạng thì 7 mesh này lại ra đúng 0. Lật mặt trong bộ nhớ thì hết. Normal map không bị lỗi này: kênh B không có pixel nào dưới 128.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| AO 7 mesh, trung bình 0–255 | hết đen hẳn | mu bàn tay 001–004: 0 lên 123, 118, 87, 44; mũi giày 0 lên 119; mảnh V 0 lên 38; vòng tay da 0 lên 118 | Đạt | ao_ghep.json |
| So với AO tính riêng trên lưới cuối, trung bình 0–1 | gần nhau | 0,48/0,50; 0,46/0,47; 0,34/0,35; 0,17/0,18; 0,47/0,47; 0,15/0,16; 0,46/0,47 | Đạt | script/bake_ao.py, scao.py |
| Cùng cách bake trên 6 mesh lành so với AO gốc | tương quan cao | r từ 0,79 đến 0,95; sai trung bình 0,08 đến 0,22 | Đạt, xem ghi chú | |
| Kênh G và B | trùng từng pixel | 0 pixel đổi ở cả 3 tệp | Đạt | ao_ghep.json |
| Kênh R ngoài 7 mesh và viền đệm | không đổi | 0 pixel đổi, 0 pixel trong mesh khác | Đạt | ao_ghep.json |
| ORM đang dùng | không đổi | sha256 của 4 tệp giữ nguyên | Đạt | |
| Khăn và các mesh đen một phần | chỉ sửa chỗ sai | trong vùng đen gốc, phần thật sự hở (AO trên 0,3) là 0% ở mọi mesh, trừ khăn 0,6% và dress 0,1%. Vùng đen là đúng, không sửa | Đạt | script/aocls.py |

Ảnh trước và sau, cùng góc và ánh sáng: ao_truoc_sau.png. Ảnh dựng bằng Blender, AO chỉ nhân vào ánh sáng môi trường.

Ghi chú: AO mới giữ giá trị tính được, không chỉnh sáng. AO gốc của ngón tay, cổ chân và cao gót sáng hơn cách bake này 0,14 đến 0,22, nên 7 mảnh có thể tối hơn giáp quanh nó một chút. Phần còn đen trong 7 mesh (37 đến 77% diện tích) chủ yếu là mặt trong áp vào giáp hoặc tay. Còn vài vệt đen nhỏ ở mép tấm mu bàn tay.

## B. FBX tam giác hóa

Cách chia lúc bake, suy từ normal map: đường chéo ngắn hơn trong 3D. Trong các tứ giác phân định được, khớp 1675/1675 ở Cloth, 2688/2707 ở ArmorLower, 1842/1925 ở ArmorUpper, 868/870 ở PK (3 mesh). Cách chia của Blender chỉ khớp khoảng 50%.

Cách chia đã dùng:
- Giáp, vải, PK có low đã bake: đúng đường chéo của low đó.
- Khăn và mặt bị cắt viền: theo hướng đường chéo của mặt nguồn.
- Xích, mắt và ít mặt không có mặt tương ứng: đường chéo ngắn trên lưới cuối.
- Head, Body: cách chia của Blender, vì A12 đổi normal theo cách này.
- 4 tứ giác lõm phải đổi đường chéo để không lật mặt.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Tam giác từng slot | như V3 | 21984, 15160, 17800, 84278, 9704, 18244, 1520; tổng 168690 | Đạt | kiem_fbx.json |
| Tứ giác còn lại | 0 | 0 | Đạt | kiem_fbx.json |
| Đỉnh, vị trí, bounds, UV | như V3 | 86078 đỉnh; lệch 0 cm; bounds trùng; UV lệch 3e-8 | Đạt | kiem_fbx.json |
| Trọng số | như V3 | lệch tối đa 0; tối đa 4 xương mỗi đỉnh | Đạt | kiem_fbx.json |
| Xương | 142, cùng tên, cha, bind pose | 142; tên, thứ tự, cha trùng; bind pose lệch 0 | Đạt | kiem_fbx.json |
| Slot | 7, cùng thứ tự | trùng | Đạt | kiem_fbx.json |
| Clip: Idle, Run, Slash, Jump, Combo3, 4 khung mỗi clip | như V3 | đỉnh lệch tối đa 0 cm | Đạt | kiem_fbx.json |
| Pháp tuyến ghi trong FBX | đúng kế hoạch | lệch 0 khi đọc thẳng tệp | Đạt | script/raw.py |
| Khăn so với high, p50/p95/p99 | p95 khoảng 5,9 độ | trước 2,97/12,63/24,5; sau 0,51/3,33/7,59 độ | Đạt | script/dolech.py |
| Cloth so với high, p95 | giảm | 7,44 xuống 1,51 độ | Đạt | script/dolech.py |
| ArmorLower so với high, p95 | giảm | 2,55 xuống 1,32 độ | Đạt | script/dolech.py |

## Vấn đề còn lại

- Chưa nhập UE, chưa mở Painter. pipeline/ue_final/b4_nhan_vat.py đã đặt nhập pháp tuyến từ tệp (FBXNIM_IMPORT_NORMALS), đúng cách cần dùng. Nếu nhập tay thì chọn Import Normals, để UE tính lại thì phần sửa khăn mất tác dụng.
- Dữ liệu trung gian để chạy lại ghep_orm.py: tgn.npz tạo bằng script/tgdump.py, rig.npz tạo bằng ../02/script/dump.py.
- ArmorUpper không có số p95 chung dùng được, vì giap_xich dùng normal riêng nên kéo cả nhóm lên 61 độ ở cả hai bản. Theo từng mesh khác, bản mới bằng hoặc tốt hơn; mức tăng lớn nhất ở p95 là 0,03 độ.
- 186 tam giác ngược hướng pháp tuyến là lỗi có sẵn của lưới (bản cũ 201), chủ yếu ở Sphere_003 và ba ngôi sao.
- gold_trim_faces.json ghi theo chỉ số mặt của lưới tứ giác, không dùng được với FBX này.
- Thư mục V3_tam_giac chỉ có SK, chưa có Anim/ và anim_info.json.

## Bước kế

Chủ dự án xem ao_truoc_sau.png vì giáp đã duyệt. Nếu đồng ý thì thử trong UE cả FBX và 3 tệp ORM, rồi mới thay bản đang dùng. Đề xuất A06: PASS phần Blender.

## Kiểm trong UE (23-12-2026, 22:52)
- Nhập `V3_tam_giac/SK_NuHiepSi.fbx` và 3 ORM mới: 0 lỗi, 0 cảnh báo; 7 slot đúng thứ tự; cao 197,57 cm; 142 xương; 17 clip nhập lại được trên lưới mới.
- Ảnh trước và sau cùng góc: `reports/A06/03/ue_truoc_sau.jpg`. Ngoài sáng không thấy lệch so với bản đã duyệt. Chưa chụp cận trong bóng râm.
- Kiểm độc lập: ba ORM chỉ đổi kênh R, kênh G và B lệch 0 pixel.
- Ngoại lệ được chấp nhận: các chỗ chồng UV nhỏ có sẵn từ UV gốc, dưới 0,4% mỗi mesh (`reports/A06/02/uv_chong.csv`).
