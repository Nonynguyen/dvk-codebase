> **Bắt đầu từ `docs/README.md`.** Tệp này là nhật ký theo giờ; phần đầu có dòng đã cũ. Trạng thái chốt: `docs/04_TRANG_THAI.md`.

# Backlog Đảo Vọng Kiếm, dừng lúc 00:16 ngày 24-12-2026

00:21: chủ dự án cho chạy lại, CHỈ các mục U1–U7, xong thì dừng. U1 texture a715, U2 đóng gói a3c6, U3+U6+U7 môi trường a3f3, U4 animation aab8, U5 nhân vật a4a0.

Tiến độ: 13/26 thẻ PASS (A01–A10, A14, A15, A16). Bản editor chơi được: `Choi_Kiem.bat`. Chưa có bản đóng gói.

## Khẩn cấp, làm theo thứ tự

| # | Lỗi | Bằng chứng | Trạng thái | Việc phải làm | Xong khi |
|---|---|---|---|---|---|
| U1 | FPS rừng quá ngưỡng: đi P01–P10 trung bình 14,4, p95 19,1 ms (cần tối đa 16,7) | `kit/reports/A16/03/di_P01_P10` | Chưa tối ưu | ProfileGPU ở P06 và lúc đi; thử từng thay đổi: bóng cỏ và lá xa, WPO làm mới VSM, Lumen ở lá | p95 dưới 14,5 ms trong editor, ảnh cùng góc không thưa đi rõ |
| U2 | Chưa cook lần nào, có thể còn lỗi chưa biết | `kit/reports/A23/01/dong_goi_tom_tat.txt` | Bản game biên dịch 0 lỗi; cấu hình đã ghi | Thêm NeverCook `/Game/DVK/Maps`; kiểm editor sau khi đổi .uproject; `touch pipeline/dong_goi/DUOC_COOK` rồi cook thử; chạy `chay_thu.sh` | Bản đóng gói mở được, đi, chém, chống kiếm, Esc, không mở cổng mạng |
| U3 | Tóc, da cháy trắng ở đồng cỏ khi máy quay về rừng tối | `kit/reports/A14/01/dieu_khien_khung.jpg`, `kit/reports/A19/03/di_4_P14.png` | Vùng hậu kỳ `vung_dong` đã có trong `anh_sang.json`, chưa vào map (map lưu 23:16) | Dựng lại map bằng `b5_canh.py`, quay 360 độ ở P14 | Không khung nào mất chi tiết tóc và da |
| U4 | Váy hở hông khi quỳ ở SlashHeavy, hở nhẹ ở Jump | `kit/reports/A10/02/ba_goc_khi_chem.png` | Dở dang: `models/nhan-vat/script/a09_vay_do.py`, `a09_vay_sua.py`; chưa xuất FBX | Chạy nốt, chỉ chỉnh xương váy, xuất vào `Anim_v3_vay`, nhập hai clip | Hông và đùi trên được che ở mọi khung |
| U5 | Chân chìm 9,3 cm khi nhảy lúc chạy, 8,7 cm lúc đi; nhân vật tụt khỏi khung khi quỳ | `kit/reports/A10/02/ue_nhay/nhay_truoc_sua.json`, `kit/reports/A13/02/ue/toc_khi_chem_manh.png` | Mã đã biên dịch lúc 00:03, CHƯA ĐO. `nhay.json` vẫn là số trước khi sửa | Đo lại 12 cú nhảy; kiểm nút nâng thân không đổi dáng các đòn; kiểm camera hạ và nâng êm | Chìm dưới 3 cm, thấy đủ người khi quỳ |
| U6 | Đồng cỏ trông thưa gươm giáo so với đề bài | `kit/reports/A19/03/tong.jpg` | Bản rải mới có 63 vũ khí trên 70 vật, chưa vào map | Dựng cùng lượt U3, xem ảnh ở tầm mắt; nếu vẫn thưa thì tăng cụm gần đường hoặc cắt cỏ quanh cụm | Mỗi ảnh P11–P15 thấy rõ nhiều cụm |
| U7 | CẦN KIỂM LẠI: mảng ca rô xám dưới đất trong rừng, quanh (-13344, -5224) | `kit/reports/A18/03/kiem_mang_xam.jpg` | Ảnh chụp khi bật `ShowFlag.Collision 1`, nên có thể chỉ do chế độ này; chưa có ảnh thường cùng góc | Chụp `A18/03/re_roi_dung_len.png` (đã có sẵn trong `ke_hoach.py`, không bật cờ). Nếu vẫn thấy: tìm slot vật liệu trống | Ảnh thường không có mảng xám |

U3 và U6 dùng chung một lượt dựng map. U4 làm trong Blender, không cần UE.

## Cập nhật 00:58 ngày 24-12-2026: chủ dự án yêu cầu DỪNG U4, U5, U6

- **U4 váy, dừng, chưa vào game.** Hai clip mới đã xuất ở `anims/kiem/fbx/vay_cho_nhap` (AS_Jump, AS_SlashHeavy), số đo `kit/reports/A09/03/do_vay.json`. Game vẫn dùng clip cũ 22:51, nên hông vẫn hở khi quỳ. Làm tiếp: chụp bản cũ, sao lưu, nhập hai clip qua b4, chụp lại, đo lại cú nhảy.
- **U5 nhảy và camera, dừng.** Nhảy đạt: chìm tối đa 0,04 cm trên 12 cú (trước 9,33). Camera khi quỳ: đo ở DLL 00:37 còn 3/47 khung cắt chân nhìn từ sau, 7/47 từ trước. Sau đó đổi thêm dòng `ArmGoal` trong DVKKnight.cpp, đã biên dịch 00:46 nhưng CHƯA ĐO. Bản trước cả hai lần sửa camera: `pipeline/ue_final/cpp/sao_luu/truoc_camera_quy`.
- **U6 gươm giáo, dừng.** Giữ bản rải trong map; ở lượt chụp 00:45, 9/10 góc P11–P15 thấy rõ cụm, P12 nhìn tới còn khó thấy (`kit/reports/A19/04/tam_mat.jpg`).
- **U7 đóng:** mảng xám chỉ do `ShowFlag.Collision`, ảnh thường không có.
- Còn chạy: U1 FPS rừng, U3 số đo cuối, U2 đóng gói (chờ U1).
- **Bản rải trong map đóng gói (01:04):** 135 món, không phải 129 của bản 00:51. Lượt dựng đã xếp hàng trước lệnh dừng U6 lưu map lúc 00:59:53. Giữ bản này để đóng gói; tọa độ bản 00:51 ở `kit/reports/A19/04/lan3/placements_weapons.json`.
- **U3 xong:** P14 quay 8 hướng, điểm sáng trên 235 ở nhân vật cao nhất 0,63% (`kit/reports/A21/03/report.md`).
- **A19 cần quyết:** map có 131 vũ khí, thẻ A19 ghi 40–70. Giới hạn trong `models/moi-truong/script/a19_check.py` đã nới lên 140 để theo yêu cầu thêm cụm; chưa phải là đạt thẻ.
- **U8 hình mờ khi chơi (chủ dự án báo 01:13):** màn hình 2560x1440 phóng 125%, `bAllowHighDPIInGameMode` tắt nên game chạy 2048x1152 rồi bị kéo giãn; bên trong dựng khoảng 72%. Đã bật DPI trong DefaultEngine.ini (chưa cook). Đang đo để chọn r.ScreenPercentage và độ làm nét ở 1440p.
- **Bản đóng gói thử đầu tiên:** `Build/dvk_20261224_0104_deve/Windows/DaoVongKiem.exe`, 948 MB, cook 0 lỗi.

## Dừng lúc 01:31 ngày 24-12-2026 để chủ dự án chơi thử

- **Bản mới nhất:** `Build/dvk_20261224_0127_deve/Windows/DaoVongKiem.exe`, cook 0 lỗi. Đã mở ngầm một lần: đúng nhân vật, tóc, thoát bình thường.
- Mới thêm: tốc độ chuột (- và +), đảo camera tay cầm (D-pad lên, phải), AutoFit trong DVKGameMode.cpp (toàn màn hình, benchmark lần đầu, dynamic resolution 13,3 ms).
- **Chưa thử:** bấm thật các nút tùy chỉnh và việc nhớ cài đặt; độ nét tự đổi ở 1440p, 4K và máy yếu; máy khác; FPS P14, P18, đoạn đi rừng trên bản đóng gói. Đã đo P06 1080p trên bản 0104: 101,9 FPS, p95 11,3 ms.
- Script đo cấu hình cố định phải thêm `-DVKNoAuto`.
- Không còn agent hay tiến trình nào chạy. Không tự khởi động lại.
- **Bản Shipping để gửi (01:43):** `Build/DaoVongKiem_Shipping_20261224.zip`, 620 MB, sha256 đầu 06b337abca59ddd9, dựng từ `Build/dvk_20261224_0134_ship`. Đã giải nén ra chỗ khác và chạy ngầm 45 giây: không văng, 0 cổng mạng, AutoFit chạy. Chưa thử trên máy khác. CPU cao trong 45 giây đầu (khoảng 13 luồng), chưa rõ lúc nào hạ.

## Các thẻ chưa đạt

| Thẻ | Đã có | Còn thiếu |
|---|---|---|
| A11 | bake_log 402 dòng, Knight.spp và Sword.spp, AO vải đã sửa và nhập | Người điều phối soát ảnh `moi_trong_ue.jpg` rồi chốt |
| A12 | Da hết đỏ (`cay_3_truoc_sau.jpg`), vải bớt bão hòa 0,27–0,37, T_Cloth bản cuối đã nhập | Thử nhập lại, slot_map từ UE, ảnh vải cạnh concept, viết report.md |
| A13 | Hết mất tóc: 860 khung đủ tóc; LOD đã tự đổi 0, 1, 2 (`lod_tung_khung.csv`) | Ảnh các góc, clip 360 độ, report.md. Phụ thuộc A12 |
| A17 | Bộ ảnh `A17/03` | Báo cáo; vài ảnh sát vòm chụp quá gần, chụp lại |
| A18 | Va chạm 35/46 rễ và ba gốc cây, ảnh `A18/03` | U7, báo cáo |
| A19 | Bản rải mới, đếm trong Blender | U6, ảnh trong UE, báo cáo |
| A20 | 5 tệp Env_*.spp, 14 bộ, so pixel | Ảnh gần và xa, phép đổi rêu ở cổng |
| A21 | Ánh sáng rừng đã vào map | U3, cặp ảnh năm mốc, clip chuyển vùng, gió |
| A22 | Đo lần 2 đã có: 0 khoảng im, đỉnh -5,1 dBFS, các đòn đã xem đúng một tiếng vút | Đọc hết `A22/02/am` và `clip`, đo hai chiều tuyến lần 2, report.md |
| A23 | Lượt 1 | U2 |
| A24 | Script và mẫu CSV | U1, đo trên bản đóng gói |
| A25, A26 | Khung hồi quy, script gom bàn giao | Chờ A23 và A24 |

Việc nhỏ: đi P18 về P01 ở tốc độ thật sau khi thêm va chạm rễ; chân trượt tới 5,5 cm khi quay hướng (đã ghi hạn chế ở A10).

## Đã quyết, không làm lại

- Giữ `r.AllowStaticLighting` mặc định. A/B ở `A12/02/ab`: tắt đi làm rừng tối thêm, cỏ P18 lộ đốm lặp, hoa văn không rõ hơn. Kênh AO trong ORM vì thế không có tác dụng trong UE.
- Kiếm 156 cm, chạy 320 cm/s, giữ sẹo lưng, chuỗi 5 đòn, C++ thay Blueprint.
- Bốn plugin ModelContextProtocol, AllToolsets, AIAssistant, Fab chỉ bật cho Editor.
- Không xuất lại Cloth từ Knight.spp: bản hậu kỳ nằm ngoài tệp đó.

## Cách chạy tiếp

- Luật chung: `pipeline/QUY_TAC_CHUNG.md`. Khóa UE: `pipeline/ue_final/khoa.sh`. Biên dịch: `pipeline/ue_final/bien_dich.sh`. Quay phim: `quay_phim.sh`.
- C++ và DLL editor khớp nhau (biên dịch 00:03). Bản game biên dịch 23:55 cũ hơn mã hiện tại, cần dựng lại.
- Sao lưu: C++ ở `pipeline/ue_final/cpp/sao_luu`, ini và .uproject ở `pipeline/dong_goi/sao_luu/20261223_235242`.
- Agent đã dừng, có thể gọi lại trong phiên này: môi trường a3f37090565f532d9; nhân vật, tóc a4a04fe2716d6a8a2; texture a715088f727a07d0d; đóng gói a3c601e0155bb6583; âm thanh a4555d9c0a6356d4c; animation aab8a04fcf44512a5; Painter a52fdabe63d706c64.
