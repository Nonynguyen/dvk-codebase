# A19 / 01 / 2026-12-23, lượt 2 (đặt lại theo địa hình và thành đã chốt)

- Trạng thái: xong phần Blender, CHƯA thử trong UE. Thực hiện: agent track Vũ khí.
- Đầu vào: heightfield_50cm.npz 19:52, placements_island.json 20:06, placements_castle.json 19:35, concept.png. Công cụ: Blender 5.2 headless, Python (numpy, Pillow).
- Đã lưu: models/moi-truong/script/a19_*.py, a19_path.json, WeaponsField.blend; models/moi-truong/fbx/Weapons (15 FBX, READY.txt, grass_clear.json); models/moi-truong/textures/Weapons (BC, N, ORM 2048); models/moi-truong/bo-tri/placements_weapons.json. Lượt 1 đã bị ghi đè; bản mock trong models/ban-tho/xuat còn nguyên.
- Nguồn ngoài: không có, hình và texture đều sinh bằng mã.
- Chưa chạy: nhập UE, gió WPO, chuyển LOD, hiệu năng. Không chạy a16_grassclear.py theo yêu cầu.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Tam giác Sword_A | <= 4000, ~35%, ~10% | 3266 / 1221 / 368 (37%, 11%) | Đạt | check.json |
| Sword_B | như trên | 2834 / 1049 / 331 (37%, 12%) | Đạt | check.json |
| Spear_A (cờ mới) | như trên | 3088 / 1160 / 448 (38%, 15%) | Đạt, LOD2 cao hơn mức 10% | check.json |
| Spear_B | như trên | 1870 / 711 / 153 (38%, 8%) | Đạt, LOD2 hơi thấp | check.json |
| Stake_A | như trên | 2360 / 840 / 247 (36%, 10%) | Đạt | check.json |
| Nhập lại 15 FBX | 1 mesh, gốc 0, 1 slot, UV 0-1 | đúng cả 15 | Đạt | check.json |
| AO trong ORM, đo trên FBX nhập lại | khác 0 | trung bình 0,76-0,92, không mặt nào gần 0 | Đạt, lượt 1 hỏng | a19_check.py |
| Số món | 40-70 | 65: 58 vũ khí, 7 cọc | Đạt | ban_do.png |
| Nghiêng | 5-25 độ | 5,1-24,2 độ | Đạt | check.json |
| Lún theo lưới địa hình | 10-30 cm | 10,6-27,3 cm | Đạt | check.json |
| Lưới vũ khí giao hay nằm trong cây, đá, rễ, tường, gò | 0 | 0 | Đạt | check.json |
| Vũ khí che cổng từ P10 (camera và mắt) | < 3% | 0% và 0%, mỗi mắt khoảng 39.800 tia | Đạt | check.json |
| Tiền cảnh P10 cách tim đường mòn thật | >= 150 cm | 166 cm | Đạt | ban_do.png |
| Các món khác cách tim đường | >= 250 cm | 274 cm | Đạt | ban_do.png |
| Cách P14 | >= 600 cm | 701 cm | Đạt | ban_do.png |
| Vũ khí nhìn thấy dọc P10-P18 | 40-70 | 42 với cỏ gốc, 48 khi hạ cỏ theo grass_clear.json | Đạt, sát ngưỡng dưới với cỏ gốc | check.json |

Phép kiểm chạy trước lần hạ màu cuối của BC (chỉ đổi màu vải và độ sáng thép, không đổi hình hay vị trí).
Tim đường mòn lấy từ đường cong của track Đảo (a19_path.json). Kiếm tiền cảnh bên phải cách đường gấp khúc nối điểm P10-P11 trong route.csv dưới 150 cm, vì đường mòn thật cong lệch khỏi đoạn thẳng đó.

## Thay đổi ở lượt 2

1. LỖI CỦA LƯỢT 1, đã sửa: khi bake, mẫu sau xóa kết quả mẫu trước, nên kênh AO = 0 trên mọi mẫu trừ cọc gỗ và BC bị tối theo. Báo cáo lượt 1 không phát hiện. Đã bake lại, cân lại màu, thêm phép đo AO.
2. Cờ dài 112 cm (trước 78), ít rủ, đuôi xé, đỏ sẫm bạc màu. Hướng lệch tối đa 18 độ quanh hướng gió để P10 và P14 đều thấy bay ngang.
3. Tiền cảnh P10: giáo cờ cách camera 4,5 m, hai kiếm ở 5-6 m sát hai mép khung. Tỉ lệ không vượt 1,0.
4. Độ cao lấy từ bản 50 cm, lệch lưới thật chỉ -0,2 đến +0,1 cm.

## Vấn đề còn lại

- Kiếm tiền cảnh vẫn nhỏ hơn concept nhiều. Camera cao 2 m còn kiếm chỉ nhô khoảng 95 cm, nên đỉnh kiếm luôn dưới chân trời và tụt khỏi đáy khung nếu gần hơn khoảng 4,5 m. Muốn giống concept phải hạ camera xuống khoảng 1 m hoặc cúi trục nhìn; ảnh canh_P10_chan_troi_concept.png là phương án cúi.
- Cỏ trong ảnh là cỏ gốc hạ tạm trong bộ nhớ, chưa phải cỏ cuối của track Đảo.
- Normal tính từ bản đồ độ cao, không bake từ lưới HIGH; chỉ AO được bake.
- Mũi giáo gãy treo cách đất 53-58 cm, dính thân bằng thớ gỗ, theo góp ý "gục sát".

## Bước kế

Track Đảo chạy cỏ theo grass_clear.json đã chốt. Nhập UE theo models/moi-truong/fbx/Weapons/READY.txt, thay toàn bộ FBX và texture lượt 1.
