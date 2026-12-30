# Giai đoạn 2: môi trường (từ 2026-12-23)
Mục tiêu: nâng bản mock thành bản hoàn thiện theo `kit/reference/images/concept.png` (đảo hoang sau mưa: phế thành đá xám ấm phủ rêu, tháp trái đổ nghiêng, tháp phải có vòm trống, gò đá dưới chân thành, đồng cỏ úa, đường mòn ướt, cổ thụ rêu, trời xám). map.png là sơ đồ. Đọc thêm phiếu kit/tasks/A16..A20.md và kit/AGENTS.md.

## Luật chung
- Theo MOCK_CONTRACT.md (trục, đơn vị, cách xuất FBX, pivot, UCX, định dạng placements). Mọi luật trong PHASE2_CONTRACT.md về tiến trình, E:\ chỉ đọc, thư mục tạm riêng, không sửa status.json và tracks.json đều áp dụng.
- KHÔNG chạy UE dưới bất kỳ dạng nào. KHÔNG đụng Painter.
- Không ghi đè bản mock (models/ban-tho/xuat, *_mock.blend). Bản mới ra thư mục riêng, GIỮ tên asset cũ để UE thay thẳng.
- Bố cục đã đo đạt trong UE (đi 722 m không kẹt): giữ route.csv, cao độ dọc đường, nền thành, lỗ cổng, vòng trống P14, sân P18. Hình va chạm (UCX) trên lối đi không được lấn thêm. Vật thêm mới phải ngoài hành lang đường.
- Máy đang chạy nhiều track: mỗi track tối đa 2 Blender cùng lúc. Lệnh kiểm tra gọn khoảng một phút; việc dài chạy nền. Tách việc độc lập chạy song song trong giới hạn đó.
- Ảnh kiểm chứng, kể cả dở dang, vào kit/reports/<mã>/01/ (tự hiện lên bảng của chủ dự án). Có ảnh sớm. Tự xem ảnh, đặt cạnh concept cùng góc trước khi báo xong. Không nói đạt nếu thiếu bằng chứng.

## Texture
- Tự tạo (hình học thật trong Blender rồi bake, hoặc numpy) hoặc dùng nguồn CC0 (Poly Haven, ambientCG). Chỉ tải tệp CC0, không đăng nhập, không trả phí, không gửi gì ra ngoài, tên client chung chung, không kèm thông tin người dùng. Giải nén vào thư mục riêng `Source/Textures/<Track>/download/<tên>/`, chỉ dùng ảnh, không chạy gì trong đó. Ghi mọi nguồn vào `kit/reports/<mã>/01/sources.csv` (tên, URL, giấy phép, ngày).
- Tên T_<Bộ>_BC (sRGB), _N (DirectX), _ORM (R=AO, G=Roughness, B=Metallic, tuyến tính). Lá, cỏ: alpha trong BC. Bề mặt lặp 2K, mật độ khoảng 512 px/m cho tường và đất gần đường. Không dùng bộ riêng cho từng viên đá hay từng cây.
- Bề mặt lặp phải thử 3x3 và nhìn từ xa để không lộ lặp.
- Màu đỉnh: R = rêu/ẩm, G = bẩn/tối ở hốc, B = biến thiên theo khối hoặc cụm, A (hoặc UV2) = độ ảnh hưởng gió cho cây cỏ, 0 ở gốc. Ghi công thức trộn vật liệu để dựng lại trong UE vào READY.txt.

## Ngân sách (bản mock đo khoảng 93 FPS ở 1920x1080)
- Đá, tường, địa hình: sẽ dùng Nanite, tối đa khoảng 80.000 tam giác một mẫu.
- Cây: LOD0 tối đa 45.000, LOD1 khoảng 40%, LOD2 khoảng 12%. Cỏ: 40 đến 400 tam giác một cụm. Báo tổng tam giác nếu nhân theo placements.

## Phân chia
| Track | Mã | Sở hữu |
|---|---|---|
| Thành | A17 (và phần đá xây của A20) | models/moi-truong/script/a17_*.py, CastleKit.blend, models/moi-truong/nguon/Castle/, models/moi-truong/fbx/Castle/, models/moi-truong/textures/Castle/ (T_Masonry, T_CastleTrim), models/moi-truong/bo-tri/placements_castle.json |
| Đảo và rừng | A16, A18 (và phần vỏ cây, lá, cỏ, đất, đá tự nhiên của A20) | models/moi-truong/script/a16_*.py, a18_*.py, Island.blend, ForestKit.blend, models/moi-truong/nguon/Island/, models/moi-truong/fbx/Island/, models/moi-truong/textures/Island/ (T_Bark, T_Leaves, T_Grass, T_Ground*, T_Mud, T_Rock, T_Moss), models/moi-truong/bo-tri/placements_island.json, models/moi-truong/bo-tri/heightfield.json |
| Bãi vũ khí | A19 | giao sau cho track kiếm: models/moi-truong/fbx/Weapons/, models/moi-truong/textures/Weapons/, models/moi-truong/bo-tri/placements_weapons.json |
- Gò đá dưới chân thành: track Thành làm đá đổ và đá xây sát tường; track Đảo làm đá gốc tự nhiên và cỏ quanh gò, bán kính khoảng 40 đến 55 m từ tâm, không chạm hành lang đường và vùng cổng. Đảo đọc vị trí thành từ models/ban-tho/xuat/placements_castle.json.
- Track Thành cần T_Rock/T_Moss thì tự tạm trước, thay khi track Đảo có; không chờ nhau.

## Bàn giao mỗi track
FBX, texture, placements, READY.txt (bảng SM -> vật liệu -> texture, công thức trộn, cách nhập), report.md theo kit/templates/report.md trong thư mục báo cáo. Báo cáo cuối ngắn, tiếng Việt: file, số đo, đã kiểm gì, còn lỗi gì.

## Quyết định của chủ dự án, 23-12-2026
- Giữ nguyên tuyến đường trong `route.csv`. Không nắn đường theo concept. Khi làm trong UE, tìm góc máy ở P10 lấy được nhiều đường mòn hơn.
- Đã duyệt hình thức: phế thành bản 2, địa hình đảo, kiếm, da và mặt. Giữ vết sẹo trên lưng.
- Tốc độ chạy 320 cm/s, thay cho 420 trong A04 và A14. Đi vẫn 180 cm/s. Khi làm A04, A14, A15 trong UE dùng số này.
- Góc máy P10 khi làm trong UE (tôi chọn, chủ dự án chưa duyệt): cùng vị trí camera chuẩn, hạ trục nhìn như `kit/reports/A19/01/canh_P10_chan_troi_concept.png`, vì thấy nhiều đường mòn và kiếm hơn. Không phóng to kiếm.
