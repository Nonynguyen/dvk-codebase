# Trạng thái và việc tiếp theo

Cập nhật 25-12-2026. Đã tách hiệu ứng thành phần chung, lửa và hồ sơ vũ khí: [vfx/](../vfx/README.md). Bản đóng gói 16:17 dựng từ mã trước khi tách; hình và nhịp như nhau. Các mục khác **chờ lệnh**.

## Mới ngày 31-12-2026

- **Làng chợ cháy, chiến trường, cầu tàu, động vật, mini map (phím M)** đã vào map V2 và bản đóng gói `dvk_lang_bando_deve`: [lang/README.md](lang/README.md).
- **Thời tiết (phím R):** [vfx/weather](../vfx/weather/docs/README.md).

## Tóm tắt

- Thẻ đạt: **13 trên 26** (A01 đến A10, A14, A15, A16). Nguồn: `kit/state/status.json`.
- Các thẻ còn lại phần lớn đã có sản phẩm trong game, nhưng thiếu ảnh, số đo hoặc báo cáo để chốt.
- Bản đang giao: Shipping `dvk_20261225_1617_ship`, có chuỗi 4 đòn, lướt né, lửa và tiếng. Đã mở cửa sổ thật, bật lửa và chém trọn một lượt, 0 cổng mạng. Bản Development 15:48 dựng từ mã trước khi đổi cách chọn mức đồ họa. Số đo tốc độ bên dưới vẫn thuộc bản 24-12.
- **Lỗi mở:** bản Shipping 15:57 văng 2 lần vì lỗi card (`nvlddmkm` 153). Từ 01-01-2027 đã có cách tránh (tắt Lumen async), mở 7 lần không văng; bản Shipping đang giao chưa có. Số liệu: `knowledge-base/ue-dong-goi.md`.
- Từ 25-12, chạy từ editor có: chuỗi 4 đòn và lướt né (mặc định), hiệu ứng chém với lửa kiểu 7 cho chuỗi thường (bật sẵn, tắt bằng `-DVKKhongFX`; chém mạnh vẫn sau cờ `-DVKHeavyFX`).

## Đã đo được

| Phép thử | Kết quả | Điều kiện |
|---|---|---|
| P06, bản đóng gói | 101,9 FPS, p95 11,3 ms | RTX 3080, 1080p, Epic, bản 01:04 |
| Đi bộ qua rừng P01 đến P10 | trung bình 9,8 ms, p95 11,9 ms (trước tối ưu 14,6 và 19,2) | Editor, 1080p, một lượt |
| Đi hết tuyến P01 đến P18 | kẹt 0, rơi 0 | Editor, tốc độ thật |
| Chân chìm khi nhảy | tối đa 0,04 cm (trước 9,33) | 12 cú |
| Cháy trắng ở đồng cỏ | cao nhất 0,63% (ngưỡng 1%) | P14, 8 hướng |
| Tốc độ chuột, đảo camera | nút ăn và được lưu vào ini | Bản 01:27, chủ dự án bấm thật, đọc từ log |
| Chuỗi 4 đòn | nối đúng 1-2-3-4 khi đứng và khi chạy | Editor, `kit/reports/FX_HEAVY/hoi_quy_dam4/test_log.txt` |
| Lướt né | đủ 8 hướng, 272 đến 322 cm, không kẹt khóa | Editor, `kit/reports/DASH/v2/test_log.txt` |
| Quãng tiến đòn 4 | 73,7 cm (clip khai 73,5) | Editor, mức `manh` |
| Bản Shipping giải nén từ zip | chạy 45 giây không văng, không mở cổng mạng | Chạy ẩn, chưa nhìn hình |

## Chưa thử

- Máy khác, card yếu, màn hình 4K, card AMD hoặc Intel.
- `AutoFit`: độ nét có nhảy thấy rõ khi chơi không; mức đồ họa chọn trên máy yếu.
- Cài đặt có được đọc lại đúng ở lần mở sau không.
- Tốc độ ở P14, P18, đoạn rừng trên bản đóng gói, và ở 1440p.
- CPU cao suốt 45 giây đầu của bản Shipping: đoán là dựng shader, chưa xác nhận lúc nào hạ.
- Tốc độ của bản đóng gói có lửa; đòn bị ngắt trước đỉnh; tiếng nghe bằng tai trên bản đóng gói.
- Bóng lá khi di chuyển, sau khi chuyển sang bóng cứng.

## Lỗi đã biết

| Lỗi | Mức | Tình trạng |
|---|---|---|
| Váy hở hông khi quỳ ở chém mạnh, hở nhẹ khi nhảy | Dễ thấy | Clip sửa đã có, chưa nhập. Chủ dự án bảo dừng |
| Camera cắt chân ở vài khung khi quỳ | Nhẹ | Đã sửa thêm một lần, chưa đo. Chủ dự án bảo dừng |
| Chân trượt tới 5,5 cm khi đang quay hướng | Nhẹ | Chưa có clip xoay người; đã ghi là hạn chế |
| Lộ khoảng 1 cm da cổ tay phải khi gập mạnh | Nhẹ | Chưa thấy ở dáng cầm kiếm |
| Bài `anim`: chém mạnh từng báo xong=0, khoa=1 | Không lặp lại | Ba lượt 25-12-2026 đều xong=1, khoa=0; nguyên nhân cũ chưa tìm ra |
| Mũi chân phải đòn 4 lún khoảng 4 cm ở một nửa khung | Nhẹ | Đã ghi, chưa sửa |
| Khung lẻ dài tới 33,7 ms trong rừng | Nhẹ | Chưa rõ nguyên nhân |

## Làm tiếp theo thứ tự này

Việc 2, 3, 4 chủ dự án đã bảo dừng. **Chỉ làm lại khi được bảo.**

1. **Hoàn tất hiệu ứng lửa và đòn 4 mức Mạnh** (danh sách trong tệp 06), rồi sửa theo phản hồi chơi thử.
2. **Nhập váy mới.**
   - Chép hai FBX trong `anims/kiem/fbx/vay_cho_nhap/` đè lên `V3/Anim/`. Bản cũ đã nằm ở `Anim_v3_vay/sao_luu/`.
   - Chạy `ue_canh.sh py b4_nhan_vat`, xem chém mạnh và nhảy từ ba góc, đo lại cú nhảy.
   - Số đo của clip: `kit/reports/A09/03/do_vay.json`. `report.md` mà `READY.txt` nhắc tới chưa được viết.
3. **Đo camera khi quỳ** với dòng `ArmGoal` hiện tại. Đạt khi thấy đủ người ở mọi khung.
4. **Quyết số gươm giáo.** Map có 131 vũ khí, đề bài A19 ghi 40 đến 70. Giới hạn trong `a19_check.py` đã nới lên 140, nên script báo qua không có nghĩa là đạt thẻ. Cần chủ dự án chọn giữ 131 hay giảm.
5. **Thử `AutoFit`** ở 1080p, 1440p, 4K và trên một máy khác.
6. **Đo A24** trên bản Development: P06, P14, P18 và đoạn rừng.
7. **Chốt các thẻ còn lại** theo bảng dưới, rồi A25 (hồi quy) và A26 (bàn giao).

## Thẻ chưa đạt

| Thẻ | Việc | Đã có | Còn thiếu |
|---|---|---|---|
| A11 | Bake | Log bake, hai tệp Painter, AO vải đã sửa | Soát ảnh trong UE rồi chốt |
| A12 | Sơn nhân vật | Da, vải đã vào game | Ảnh cạnh concept, thử nhập lại, báo cáo |
| A13 | Tóc | Đủ tóc ở 860 khung, LOD tự đổi | Ảnh các góc, clip 360 độ, báo cáo |
| A17 | Thành | Bộ ảnh `A17/03` | Chụp lại vài ảnh vòm, báo cáo |
| A18 | Rừng | Va chạm rễ và gốc, ảnh `A18/03` | Báo cáo |
| A19 | Gươm giáo | 131 vũ khí trong map | Quyết số lượng, báo cáo |
| A20 | Vật liệu cũ | 5 tệp Painter, 14 bộ texture | Ảnh gần và xa, phép đổi rêu ở cổng |
| A21 | Ánh sáng, gió | Sửa cháy trắng, có số đo | Ảnh năm mốc, clip chuyển vùng |
| A22 | Âm thanh | 0 khoảng im, mỗi đòn một tiếng vút | Nghe bằng tai, tuyến hai chiều, báo cáo |
| A23 | Đóng gói | Development và Shipping chạy được | Báo cáo tổng hợp trên bản mới |
| A24 | Tốc độ | P06 | P14, P18 |
| A25 | Hồi quy | Script | Chạy trên bản đóng gói |
| A26 | Bàn giao | Script `gom_ban_giao.py` | Chờ A24, A25 |

## Đã quyết, đừng làm lại

- Kiếm dài 156 cm theo concept, không phải 100 cm như thẻ A07.
- Chạy 320 cm/s, đi 180 cm/s.
- Chuột trái là chuỗi 4 đòn `AS_Light1..4` (thay chuỗi 5 đòn từ 25-12). Đòn 1, 2, 3 đã duyệt; đòn 4 chốt mức Mạnh.
- Tham số lửa kiểu 7, kiếm nung và aura đã chốt, nguyên văn ở [LUA_TREN_KIEM](../vfx/fire/docs/LUA_TREN_KIEM.md).
- C++ thay cho Blueprint. Giữ vết sẹo trên lưng. Giữ nguyên tuyến đường đề bài.
- Giữ `r.AllowStaticLighting` mặc định. Số liệu A/B: `kit/reports/A12/02/ab`.
- Giữ vật liệu lưỡi kiếm. Lưỡi trông nâu là do phản chiếu mặt đất: `kit/reports/A07/03`.

## Sao lưu

| Thứ | Chỗ |
|---|---|
| C++ theo mốc | `pipeline/ue_final/cpp/sao_luu/`. `truoc_tuy_chinh` là trước khi thêm tùy chỉnh và `AutoFit`; `truoc_camera_quy` là trước khi sửa camera quỳ |
| Config, .uproject | `pipeline/dong_goi/sao_luu/` |
| Map | `pipeline/ue_final/sao_luu_map/` |
| Chuỗi đòn, hiệu ứng, từng mốc 25-12 | `pipeline/ue_final/sao_luu_light_*`, `sao_luu_truoc_lua_kieu7`; bảng ở tệp 06 |
| Tài liệu trước 25-12 | `Luu_tu_nhap/sao_luu_tai_lieu_20261225/` |
| Clip váy cũ | `anims/kiem/fbx/vay_cho_nhap/sao_luu/` |
| Nhân vật, texture bản cũ | `Luu_tu_nhap/_truoc_*`, các tệp `Knight_v00*.blend` |

Từ 30-12-2026 dự án dùng git, chia 3 repo; xem [CAU_TRUC.md](CAU_TRUC.md). Các chỗ sao lưu trong bảng trên chỉ có ở thư mục cũ, không đưa vào git.

## Nhật ký chi tiết

- `pipeline/BACKLOG.md`: diễn biến theo giờ tới 24-12, có bằng chứng từng mục. Chưa ghi phần 25-12.
- `pipeline/LIGHT_COMBO.md`, `pipeline/PLAN_HEAVY_FX.md`: nhật ký chuỗi đòn và hiệu ứng.
- `kit/reports/`: báo cáo, ảnh, số đo theo thẻ. Tốc độ rừng ở `kit/reports/U1/`.
