# A17 (và phần đá xây A20) / 01, lượt 2 / 2026-12-23

- Trạng thái: xong phần Blender và texture. Chưa thử trong UE. Không sửa status.json, không đánh PASS. Thực hiện: agent track Thành.
- **Tháp trái đã dời khỏi vị trí mock: ue_y -2950 sang -2350, UCX dời theo. Va chạm quanh tháp, đá chặn sân và gò đá phải thử lại trong UE.**
- Đầu ra: models/moi-truong/fbx/Castle/ (17 SM và READY.txt), models/moi-truong/textures/Castle/, models/moi-truong/bo-tri/placements_castle.json, models/moi-truong/blender/CastleKit.blend, a17_*.py. Bản mock còn nguyên trong models/ban-tho/xuat.
- Dựng lại: models/moi-truong/script/a17_run.sh (cần A17_VENV và A17_TMP). Kiểm: a17_05_check.py.

## Đã đổi ở lượt 2

1. Tháp trái dời 6 m về phía cổng, tường gãy nối dài 4 m về phía tháp, gò đổ nối liền hai bên. Khoảng trống nhìn chính diện ở độ cao 6 đến 8 m: từ 14,2-15,5 m còn 4,2-5,5 m (30 đến 35 %).
2. Mẫu mới SM_MossMound, 3 gò ở chân tháp phải và tường đông nam, kèm 5 SM_Rock. 6 SM_Rock của mock ở đó lún thêm 60 đến 109 cm.
3. Dây leo từ 11 lên 37 vật. Rêu tăng ở trụ cổng, chân tháp phải, mặt trên gờ (số đo ở bảng). Mép rêu thẳng ở mặt trong tường không còn thấy trong P18_ra.png.
4. SM_WallB, SM_WallC, trộn 13/13/12, không có hai tường kề nhau cùng mẫu.
5. UCX đá vụn làm lại sát mép đá; đá chặn sân lùi 147 cm (hàng trước) và 60 cm (hàng sau).
6. SM_Gate 78.336, SM_TowerBroken 78.813 tam giác.

## Phép thử

| Phép thử | Mong đợi | Thực tế | Kết quả |
|---|---|---|---|
| Nhập lại 17 FBX vào Blender | 1 UV, màu đỉnh Col, UCX lồi | đủ, 73 UCX đều lồi | đạt |
| Khe hở tường nam, đông, tây (tia 5 cm) | 0 | 0 trên lưới nhìn và UCX | đạt |
| Hành lang cổng 3 m, ue_x -4000 đến -2600 | trống | 0/2368 tia bị chặn | đạt |
| Đường P16-P17-P18 rộng 4 m | trống | 0 chạm UCX | đạt |
| Capsule r 40, cao 190 cm, P16 đến P18 | không chạm | 0 chạm; hẹp nhất cách UCX 2,25 m, lưới nhìn 2,17 m tính từ trục | đạt |
| Đường mòn ue_x -7000 đến -4000, tính từ tim đường | từ 2 m | UCX gần nhất 3,35 m, đá nhìn thấy 3,01 m | đạt |
| Bề rộng trống trước cổng | 18,32 m như mock | 18,32 m (lượt 1 bị thu còn 12,69 m) | đạt |
| Bán kính quay tại P18 | 4,62 m như cũ | 4,62 m | đạt |
| Đá chặn sau sân | không lọt | 0/948 tia lọt | đạt |
| Đá trong sân nhô trước UCX | gần 0 | tối đa 0,11 m (lượt 1: 1,38 m) | đạt |
| Mép UCX đá trong sân so với mock | không lấn sân | lùi 0,03 đến 1,50 m ở mọi điểm đo | đạt |
| Mảnh lơ lửng | 0 | 0/14.377 khối | đạt |
| Vị trí mock ngoài nhóm đá vụn | chỉ đổi phần được phép | 94/111 giữ nguyên; đổi 17: tháp trái, 2 tường gãy, 8 đá chặn sân, 6 đá gốc (chỉ độ cao) | đạt |
| Tam giác một mẫu | dưới 80.000 | cao nhất SM_TowerIntact 79.740 | đạt |
| Tổng tam giác | báo cáo | 4.950.117, 276 vật (lượt 1: 4.307.209, 239 vật) | - |
| Rêu trên đá, trụ cổng (ước tính từ màu đỉnh) | khoảng gấp đôi | 35 % lên 55 % diện tích, chưa kể dây leo | chưa tới gấp đôi nếu chỉ tính rêu |
| Rêu trên đá, chân tháp phải | khoảng gấp đôi | 40 % lên 55 %, chưa kể dây leo | như trên |
| Rêu mặt trên gờ, đỉnh tường | khoảng gấp đôi | 71 % lên 84 % | không thể gấp đôi |
| P10 và chính diện cạnh concept | nhận ra cổng, hai tháp, gò đá | nhận ra | đạt bằng mắt |

Phép đo khe tường nam phần cao lượt này bắt đầu từ E -17,4 (lượt 1: E -13,5) vì tường dài thêm. Số liệu: check.json; ba dòng rêu và dòng mép UCX so mock đo bằng script riêng, không nằm trong check.json. Ảnh: so_sanh_P10_concept.jpg, so_sanh_chinh_dien.jpg, P10, concept, P17, P18_ra, P18_vao và các ảnh cận.

## Vấn đề còn lại

- Chưa nhập UE: Nanite, màu đỉnh, vật liệu, va chạm mới và FPS chưa đo. Dây leo không dùng Nanite, tổng khoảng 395.000 tam giác masked.
- Từ P10 (nhìn chéo) gò rêu bên phải bị che gần hết; nhìn chính diện thấy rõ nhưng vẫn thấp và hẹp hơn concept.
- Rêu ở mặt đứng tường thường giảm nhẹ (ước tính 22 % xuống 17 %) khi bỏ dải rêu thẳng. Tăng bằng MossAmount trong MI nếu cần.
- Sát mặt đá góc cổng (dưới 1 m) còn vài mảng đổi hướng texture; chân gò đổ có chỗ texture kéo sọc nhỏ (chan_go.png).
- Mặt đất, trời trong ảnh chỉ là nền tạm.

## Bước kế

Track UE nhập lại theo READY.txt, đi lại P16 đến P18 và quanh tháp trái, đo FPS. Track Đảo và Cỏ xem lại vật đặt quanh thành theo placements mới.

## Duyệt

Chủ dự án duyệt trong phiên 23-12-2026: hình thức phế thành bản 2. Phần kiểm trong UE chưa làm.
