# A18 / 01 / 2026-12-23

- Trạng thái: đã xuất tệp, chờ thử trong UE. Agent track Đảo và rừng.
- Đầu vào: cây, rễ, cỏ của bản mock (pivot và UCX), texture CC0 trong sources.csv. Công cụ: Blender 5.2 chạy nền, Python.
- Tệp ra: SM_Tree_A/B/C, SM_Root_A/B, SM_Grass_A/B/C, SM_Fern_A, SM_Bush_A kèm LOD1, LOD2; SM_TreeBG_A/B/C kèm LOD1; T_Bark, T_Moss, T_Leaves, T_LeavesBG, T_Grass; models/moi-truong/blender/ForestKit.blend.

| Phép thử | Mong đợi | Thực tế | Kết quả | Bằng chứng |
|---|---|---|---|---|
| Tam giác cây LOD0 | tối đa 45.000 | A 33.146, B 32.452, C 37.543 | Đạt | ../../A16/01/check.json |
| LOD1, LOD2 của cây | khoảng 40%, 12% | 37-38%, 8-9% | Đạt | 05_LOD_cung_co.jpg |
| Tam giác cỏ, bụi LOD0 | 40-400 | 120, 180, 168, dương xỉ 176, bụi 36 | Bụi thấp hơn mức 40 | build.json |
| Lá trên nền trời sáng | không viền trắng | không thấy viền | Đạt | 04_la_nguoc_sang.jpg |
| Lá bị cắt ở mép ô atlas | không có | alpha mép ô bằng 0 | Đạt | 00_atlas.jpg |
| Tam giác cây rừng nền | tối đa 2.000 | A 1.516, B 1.502, C 418; LOD1 590, 604, 152 | Đạt | bgforest.json |
| Rừng nền thêm vào | ghi số đo | 638 vật, +613.832 tam giác LOD0 (238.276 nếu tất cả LOD1); bỏ 16 cây cũ trong khe biển | Ghi nhận | bgforest.json |
| Số cụm cỏ và bụi | dày như concept | 25.938 cụm, 3,82 triệu tam giác nếu tất cả ở LOD0 | Ghi nhận | build.json |
| Cây LOD0 toàn đảo | ghi số đo | 515 cây, 17,5 triệu tam giác | Cần LOD | check.json |
| Tổng quanh người chơi theo LOD, cull đề xuất, tính cả 360 độ | ghi số đo | P06 9,3 triệu; P10 8,2 triệu; P12 7,8 triệu; P14 7,0 triệu | Chưa đo FPS | check.json |

## Vấn đề còn lại

- Chưa thử trong UE: gió, alpha của mip xa, bóng đổ, FPS. Rừng P06 nặng nhất.
- Vỏ thân mới lệch ra ngoài UCX cũ khoảng 0,1 đến 0,3 m ở phần trên 2 m; chân thân đã có thêm khối om.

## Bước kế

Nhập theo models/moi-truong/fbx/Island/READY.txt, đo FPS ở P06 và P14, rồi chỉnh khoảng LOD và cull.
