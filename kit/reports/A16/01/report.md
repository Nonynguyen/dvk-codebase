# A16 / 01 / 2026-12-23

- Trạng thái: đã xuất tệp, chờ thử trong UE. Agent track Đảo và rừng.
- Đầu vào: kit/reference/route.csv, bản mock đảo, models/moi-truong/bo-tri/placements_castle.json (19:35), grass_clear.json (bản 20:15). Công cụ: Blender 5.2 chạy nền, Python với numpy và opencv. Không mở UE, không mở Painter.
- Tệp ra: models/moi-truong/fbx/Island, models/moi-truong/textures/Island, models/moi-truong/bo-tri/placements_island.json, models/moi-truong/bo-tri/placements_grass.json, models/moi-truong/bo-tri/heightfield.json, models/moi-truong/bo-tri/heightfield_50cm.npz, models/moi-truong/blender/Island.blend. Cách nhập ở models/moi-truong/fbx/Island/READY.txt.
- Quay lại bản trước: bản mock còn nguyên ở models/ban-tho/xuat.

| Phép thử (nhập lại FBX đã xuất) | Mong đợi | Thực tế | Kết quả | Bằng chứng |
|---|---|---|---|---|
| Cao độ 18 điểm so với route.csv | giữ nguyên | lệch tối đa 0,2 cm | Đạt | check.json |
| Độ dốc trên đường | không tăng so với mock | 6,09 độ, mock 6,09 độ | Đạt | check.json |
| Capsule 40 x 190 cm đi 1.343 điểm, chỉ tính UCX của đảo | không chạm | 0 chạm, khe hẹp nhất 2,01 m | Đạt | check.json |
| heightfield.json so với lưới, tại 65 vũ khí | sát hơn -4..+13 cm | -3,2..+2,4 cm | Đạt | check.json |
| heightfield.json so với lưới, toàn đảo | ghi số đo | p50 0,1; p95 2,0; lớn nhất 40 cm | Ghi nhận | check.json |
| heightfield_50cm.npz tại vũ khí | ghi số đo | -0,1..+0,2 cm | Ghi nhận | check.json |
| Cây, đá, rễ lơ lửng | không có | gốc đều thấp hơn mặt đất ít nhất 3 cm | Đạt | check.json |
| Đá tự nhiên chồng gò của thành | không có | 0 | Đạt | check.json |
| Tam giác một manh địa hình | khoảng 80.000 | lớn nhất 79.726, tổng 373.048 | Đạt | build.json |
| P10 nhìn cổng, hai tháp bị cây che (mắt và camera) | cổng dưới 3%, tháp dưới 10% | 0%, 0%, 0% | Đạt | sight.json |
| Dọc P10 đến P12, 35 điểm cách 1 m | ghi số đo | mắt: cổng vượt 3% ở 3 điểm; camera: 4 điểm, có lúc 100% | Còn che khi đi ngang cây phải | sight.json |
| Đường chân trời hai bên thành bị cây che, P10 / P12 / P14, ở góc cao 1, 2, 3, 4 độ, khung 110 độ | ít nhất 85% | P10 87,0-93,3%; P12 87,7-90,2% ở 1-3 độ, 79,8% ở 4 độ; P14 94,3-99,2% | Đạt ở 1-3 độ; P12 ở 4 độ chưa đạt | a16_sight.py -- --skyline |
| Khe hở nhìn ra biển | 1-2 khe | P10 thấy một khe bên phải tháp phải, P12 và P14 có khe hẹp; phép đo ghi khe P10 1,5 độ, P12 2,2 độ, P14 không có; trong ảnh khe P10 là trời sương sáng, chưa rõ mặt nước | Một phần | P10_eye.jpg, P12_eye.jpg, P14_eye.jpg |
| Cỏ quanh vũ khí | cỏ ngắn 15-25 cm, không có mảng tròn trống | thêm 3.127 cụm ngắn, mép cao dần trong 90 cm | Đạt; dải đất dọc đường ở P14 vẫn thưa cỏ | P14_eye.jpg, P14_left.jpg |
| Cục rêu ở cây khung phải | không còn | đã thay bằng cành khác | Đạt | P10_canh_concept.jpg |
| Lặp 3x3 | không thấy ô | T_Rock, T_Mud còn nhịp nhẹ khi nhìn từ xa | Chấp nhận được | 00_texture_3x3.jpg |
| P10 cạnh concept | cùng bố cục | xem ảnh | Chờ chủ dự án duyệt | P10_canh_concept.jpg |

## Vấn đề còn lại

- Chưa nhập vào UE: chưa thử va chạm thật, vật liệu, ánh sáng, FPS.
- Cây khung bên phải nằm giữa đường và thành nên khi đi ngang qua sẽ che cổng khoảng 3 đến 4 m.
- Đường mòn ở P10 nằm góc phải dưới, không chạy giữa khung vào cổng như concept, vì route.csv được giữ nguyên.
- Cỏ đã khớp grass_clear.json 20:15, bản track vũ khí ghi là đã chốt.
- Tán rừng nền đã bỏ các tấm lá rời trên đỉnh (20:21), nên thấp hơn bản trước một ít; chưa thử trong UE.
- Capsule chưa tính UCX mới của thành.

## Bước kế

1. Chỉ chạy lại a16_grassclear.py nếu grass_clear.json đổi nội dung.
2. Nhập UE theo READY.txt, xoá actor đảo cũ trước khi đặt, đi thử P01 đến P18.
