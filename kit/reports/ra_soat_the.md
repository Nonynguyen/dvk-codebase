# Rà soát 26 thẻ, Đảo Vọng Kiếm

Chốt số liệu lúc 22:00 ngày 2026-12-23. Đường dẫn tính từ `kit/reports/`, trừ khi bắt đầu bằng `../../`. Tôi không chạy UE và không sửa `state/status.json`.

## Kết luận

- **Chốt PASS được ngay: A04.** A01, A02, A05 đã PASS và bằng chứng của A05 vẫn đúng.
- **Đủ nội dung, chỉ chờ thẻ trước: A08** (chờ A06).
- **Gần chốt:** A16, A17, A18 và A19. Bản đồ V2 đã dựng và đi hết tuyến hai chiều, mỗi thẻ còn thiếu vài ảnh trong UE.
- **Chưa thẻ nào khác đủ bằng chứng.** A03 là thẻ chặn nhiều nhất: năm thẻ phụ thuộc trực tiếp vào nó.

Lượt đi trên V2 lúc 21:56: 18 mốc, đi 180 cm/s, về 320 cm/s, 731,8 m, kẹt 0, rơi 0, dịch chuyển cưỡng bức 0 (`A21/01/route/test_log.txt`).

**Hai điểm cần theo dõi trên V2:**

1. Nhân vật hiện màu trắng, da đen, mất tóc trong những ảnh chụp đầu mỗi lần chạy: P01, P06, P10 ở `A21/01/lan1/` và P01 ở `A21/01/route/`. Lượt chụp 21:58 (`A21/01/lan2/`) không còn lỗi này ở cả sáu ảnh. Có thể do shader hoặc texture chưa dựng xong ở lần chạy đầu, chưa xác minh. Bản đóng gói mở lần đầu trên máy sạch phải kiểm lại điểm này.
2. Khung hình dọc tuyến trung bình 125,6 ms, P95 260,3 ms ở 1280x720, trong khi bản khối thô là 9,6 ms. Lượt này chạy trong editor, có thể đang dịch shader, và máy còn mở Blender, nên chưa phải số để kết luận. Cần đo lại sớm, trước khi tới A24.

## Bảng tổng

| Thẻ | Trạng thái đề xuất | Cần UE cho việc còn lại |
|---|---|---|
| A03 | ACTIVE | Có, và Painter |
| A04 | **PASS** | Không |
| A05 | PASS, giữ nguyên | Không |
| A06 | ACTIVE | Không, cần Blender |
| A07 | ACTIVE | Có |
| A08 | TODO, đủ nội dung, chờ A06 | Không |
| A09 | TODO, đã có sản phẩm | Không, cần Blender |
| A10 | TODO, đã có sản phẩm | Có |
| A11 | ACTIVE | Không |
| A12 | TODO, đã có sản phẩm | Có |
| A13 | ACTIVE | Có |
| A14 | TODO, đã có sản phẩm | Có |
| A15 | TODO, đã có sản phẩm | Có |
| A16 | ACTIVE sau khi A04 PASS | Có |
| A17 | TODO, gần đủ, chờ A03 và A16 | Có, một ảnh |
| A18 | TODO, đã có sản phẩm | Có |
| A19 | TODO, đã có sản phẩm | Có |
| A20 | TODO, đã có sản phẩm | Có |
| A21 | TODO, mới có ánh sáng tạm | Có |
| A22 | TODO, âm đang được làm | Có |
| A23 | TODO | Có |
| A24 | TODO | Có, bản đóng gói |
| A25 | TODO | Có, bản đóng gói |
| A26 | TODO | Không |

`tools/next_task.py` báo REVIEW khi một thẻ ACTIVE mà thẻ trước chưa PASS. Hiện A07, A11 và A13 đang bị báo như vậy. Vì thế tôi giữ TODO cho các thẻ đã có sản phẩm nhưng chưa mở được.

## Từng thẻ

### A03. Thử tỷ lệ và đồng bộ vật liệu: ACTIVE

- **Bằng chứng:** khối thử nhập UE đúng trục và cỡ, sai số dưới 0,1 cm (`MOCK/ue/import_log.txt`, dòng AXIS TEST). Thông số nhập xuất gom ở `A03/01/preset.md`.
- **Thiếu:** `../../models/chung/painter/Test.spp`; khối thử và mảng tường trong `../../models/moi-truong/fbx/Test` (hiện chỉ có armor_upper_low.fbx); `MI_Test`; phép đổi nhám 0,25 lên 0,75; hai ảnh cùng góc; số tài nguyên trước và sau; ghi rõ nhập lại tự động hay thủ công.
- **Việc tiếp theo:** tạo Test.spp có dải sơn, xuất hai lần cùng tên với nhám 0,25 rồi 0,75, nhập vào `/Game/DVK/Test`, chụp hai ảnh cùng góc và đếm tài nguyên.
- **Cần UE:** có.

### A04. Bản khối thô và tuyến đi: đề xuất PASS

- **Bằng chứng:** `A04/01/report.md`, `route_asbuilt.csv`, `route_test.csv`, `test_log.txt` và năm ảnh P01, P06, P10, P14, P18. Đi P01 đến P18 hết 200,8 s, 360,9 m; chạy về tới P01; kẹt 0, rơi 0. Tháp thấy mờ từ P01.
- **Lưu ý khi duyệt:** đo trên bản khối thô, lượt về ở 420 cm/s. Thời gian đi 3 phút 21 giây là khi không dừng ngắm. Không có video, thẻ cho phép thay bằng nhật ký có thời gian.
- **Thiếu:** không.
- **Việc tiếp theo:** duyệt và ghi vào `status.json`.
- **Cần UE:** không.

### A05. Xích và chi tiết giáp: PASS, giữ nguyên

- **Bằng chứng:** `A05/01/report.md`, `chains_compare.csv`, `cmp_1m.png`, `cmp_nghieng_3m.png`. Tôi đã mở ảnh, khớp báo cáo.
- **Thiếu:** không.
- **Việc tiếp theo:** không có.
- **Cần UE:** không.

### A06. UV, slot và cặp bake: ACTIVE

- **Bằng chứng:** `A06/01/uv_slots.csv`, `bake_pairs.csv`, `checker.png`, danh sách ngoại lệ trong `report.md`. Bảng mới `so_dinh_ban_rig_v3.csv` so v004 với bản rig đang dùng.
- **Thiếu:** số đỉnh chưa khớp bản dùng để gán trọng số, đây là điều kiện đạt của thẻ:

| Slot | v004, tam giác | Bản rig V3, tam giác | Chênh |
|---|---|---|---|
| ArmorLower, PK, Eye | 100.958 | 100.958 | 0 |
| ArmorUpper | 21.814 | 21.984 | +170 |
| Cloth | 17.224 | 17.800 | +576 |
| Head | 2.134 | 9.704 | +7.570 |
| Body | 4.770 | 18.244 | +13.474 |

  Bảng cặp bake và UV còn đo trên khăn cũ. 10 tam giác ở `mieng_vai_tay_low` chưa phân định. `giap_canh_chim_ngoai` chưa có cặp; cần ghi là dùng bake có sẵn và được chấp nhận.
- **Việc tiếp theo:** lấy lưới trong `Knight_Rig.blend` làm bản v004 cuối, chạy lại bảng UV và cặp bake cho Cloth, ArmorUpper, Head, Body.
- **Cần UE:** không. Cần Blender nhẹ.

### A07. Kiếm: ACTIVE

- **Bằng chứng:** `A07/01/check.json` (156 cm), `lod_0_1_2.png`; UE đo 28,3 x 5,8 x 156,0 cm; tay giữ cán trong mọi động tác ở `A10/ue_test1` và `ue_test2`; lún tối đa 1,8 mm khi đi và chạy (`A10/full`).
- **Thiếu:** ảnh kiếm cuối cạnh thước và bàn tay. Lưỡi trong UE trông nâu tối hơn bản Blender. A03 chưa PASS.
- **Việc tiếp theo:** chụp trong UE một ảnh cận tay cầm kiếm có thước 156 cm, ánh sáng trung tính.
- **Cần UE:** có.

### A08. Bộ xương: TODO, đủ nội dung, chờ A06

- **Bằng chứng:** `A08/01/report.md`, `bones.csv`, `doi_xung.csv`, `tu_the_nghi_3_huong.png`, `thu_khop.png`. Có 142 xương, một gốc, mọi scale bằng 1. Tay chân lệch gương dưới 1 mm. Gối gập về trước, khuỷu gập ra sau. `Knight_Rig.blend` thay cho v005.
- **Thiếu:** chỉ còn A06 PASS.
- **Việc tiếp theo:** chốt A06 rồi duyệt A08.
- **Cần UE:** không.

### A09. Trọng số và phần phụ: TODO, đã có sản phẩm

- **Bằng chứng:** `A09/01/weights.csv` (tối đa 4 xương mỗi đỉnh, tổng 1,0), `tu_the_v3_va_moi.png`, báo cáo có danh sách vùng chỉnh tay.
- **Thiếu:** số đo mọi khung cho bộ clip V3 đang dùng (số hiện có là của bộ v2_cmu). `models/nhan-vat/fbx/Hair_xuong/Anim_v3_dot2/READY.txt` ghi AS_SlashHeavy chưa đạt: váy cắt giáp chân tới 129 cặp mặt, giật 37 cm/khung²; AS_Jump còn giật ở váy trước. Lượt A09 trước còn da lọt qua giáp 9 đỉnh ở Slash và xích chìm 9 mm.
- **Việc tiếp theo:** chạy bộ kiểm A09 trên 12 clip V3, sửa váy ở SlashHeavy và Jump.
- **Cần UE:** không. Cần Blender.

### A10. Nhập nhân vật và chuyển động: TODO, đã có sản phẩm

- **Bằng chứng:** `A10/01/chieu_cao.csv`: FBX 197,57 cm, UE 197,57 cm. UE có 142 xương, một kiếm scale 1. Ảnh Idle, Walk, Run ở `A10/ue_test1`, `ue_test2`, `ue_test3`.
- **Thiếu:** ảnh cây xương trong UE; video thử trong UE (các mp4 hiện có là Blender); số đo trượt chân tin được. `ue_test2` đo trung vị 17 cm/s khi đi và 38 cm/s khi chạy, còn thước mới ở `ue_test3` trả về 0 bước. `ue_test3` cũng dừng trước khi ghi `test_log.txt`, có thể do giới hạn 85 giây trong `dung_va_thu.sh`.
- **Cần quyết:** `A10/qa_v3_tu_chay/dot2_sua1/report.md` báo lỗi ở AS_Run, AS_Slash, AS_SlashMove, AS_Jump và AS_WalkToIdle vì lệch dáng so với clip nguồn. Một phần có thể do cố ý đổi thế tay kiếm. Bản Jump và SlashHeavy trong UE là bản 21:37, clip đã sửa sau đó.
- **Việc tiếp theo:** sửa thước trượt chân, nâng giới hạn thời gian, chạy lại một lượt có quay video và ảnh cây xương.
- **Cần UE:** có.

### A11. Bake: ACTIVE

- **Bằng chứng:** `Knight.spp`, `A11/01/bake_log.csv`, `relief.png`, `lan4_het_xuyen.png`. Bảng mới `bake_kiem.csv` ghi thông số bake kiếm.
- **Thiếu:** không có `Sword.spp` vì kiếm bake bằng Blender. Còn vệt nhỏ trên normal vải. A03, A06, A07 chưa PASS.
- **Việc tiếp theo:** chủ dự án xác nhận chấp nhận kiếm bake bằng Blender thay cho Sword.spp.
- **Cần UE:** không.

### A12. Sơn và vật liệu nhân vật: TODO, đã có sản phẩm

- **Bằng chứng:** đủ texture, MI đã có trong UE và gán đủ 7 slot thân và slot kiếm. Bảng mới `A12/01/slot_map.csv`. `A21/01/route/P14.png` và `P18_back.png` cho thấy xích và cánh chim rõ từ sau.
- **Thiếu:** sáu ảnh UE ở ánh sáng trung tính và ngoài trời; thử nhập lại không tạo texture trùng. Váy trong UE xanh sáng và bão hòa, cần so với concept. Lỗi nhân vật trắng ở lần chạy đầu đã hết ở lượt 21:58, cần kiểm lại trong bản đóng gói.
- **Việc tiếp theo:** chụp sáu ảnh UE đúng góc của thẻ rồi nhập lại một texture và đếm tài nguyên.
- **Cần UE:** có.

### A13. Tóc: ACTIVE

- **Bằng chứng:** `Knight_Hair.blend`, SM_Hair có 3 LOD (22.214, 13.302, 6.556 tam giác), chủ dự án đã duyệt dáng. Trên V2 búi tóc đọc rõ từ sau (`A21/01/route/P14.png`).
- **Thiếu:** ảnh UE từ bên và trên đầu, clip xoay 360 độ ở hai khoảng cách, xem đổi LOD. Lọn tóc xuyên cổ áo 22,7 mm khi chạy (`A10/full`); SM_Hair đang gắn cứng.
- **Việc tiếp theo:** dùng SK_Hair có xương lọn tóc thay SM_Hair, rồi quay clip 360 độ.
- **Cần UE:** có.

### A14. Điều khiển và camera: TODO, đã có sản phẩm

- **Bằng chứng:** `A14/01/anh_xa_ten.csv` nối từng tên trong đề với mã C++. Bản khối thô: W theo camera sau khi xoay 90 độ, nhả Shift về 180, chuột xoay ngang (`MOCK/ue/test_log.txt`). Bản V2: 180 và 320 đúng.
- **Thiếu:** không có tài sản BP_Knight, GM_DVK, IMC, IA, ABP, BS_Move vì làm bằng C++. Camera co ở gốc cây chưa từng xảy ra trong bài thử (0 khung). Chưa có clip thử đầu vào. Esc chưa thử trong bản đóng gói.
- **Việc tiếp theo:** thêm bài thử lùi camera vào gốc cây ở P06, quay clip đầu vào trên V2; chủ dự án xác nhận dùng C++ thay Blueprint.
- **Cần UE:** có.

### A15. Đòn chém: TODO, đã có sản phẩm

- **Bằng chứng:** bản khối thô đạt 10 đòn đứng và 10 đòn đi, giữ chuột 3 giây ra 1 đòn, bấm dồn 7 lệnh ra 1 đòn, ngắt giữa chừng không kẹt (`MOCK/ue/slash_test.csv`, `test_log.txt`). V2 mới thử lẻ ở `A10/ue_test2`.
- **Thiếu:** `slash_test.csv` trên V2, clip quay từ bên và từ sau. Khi đi, V2 phủ đòn lên thân trên chứ không dùng montage, nên cột `montage_starts` sẽ đếm sai.
- **Việc tiếp theo:** sửa bộ đếm cho đòn khi đi rồi chạy `-DVKMode=slash` trên V2.
- **Cần UE:** có.

### A16. Đảo và bờ biển: ACTIVE sau khi A04 PASS

- **Bằng chứng:** `Island.blend`, `A16/01/ue_v2/route_asbuilt_v2.csv` (34 lượt mốc, chân lệch cao độ -4 đến +7 cm), kẹt 0, rơi 0, P01 không dưới nước. Kích thước lưới trong UE khớp FBX. Địa hình đã duyệt.
- **Thiếu:** ảnh hiển thị va chạm ở P01, P10, P18. Chưa ảnh UE nào thấy biển ở bờ hoặc qua khe cây; P01 đang nhìn vào rừng.
- **Việc tiếp theo:** chụp ba ảnh chế độ va chạm, một ảnh quay ra biển ở P01 và một ảnh khe cây nhìn ra biển.
- **Cần UE:** có.

### A17. Thành: TODO, gần đủ

- **Bằng chứng:** `CastleKit.blend`, 17 SM trong `/Game/DVK/V2/Environment/Castle`. `A17/01/danh_muc_kich_thuoc.csv`: UE lệch FBX tối đa 0,1 cm, đủ khối va chạm. Ảnh đối chiếu `so_sanh_P10_concept.jpg`, `so_sanh_chinh_dien.jpg`. `ue_v2/P10.png` thấy cổng và tháp gãy; đi vào sân và quay ra không kẹt.
- **Thiếu:** A03 và A16 chưa PASS. Ở P14 có một lỗ nhỏ thấy trời cạnh chân tháp trái, cần xác nhận là chỗ vỡ có chủ ý.
- **Việc tiếp theo:** chụp gần chỗ nối tháp trái với tường ở P14.
- **Cần UE:** có, một ảnh.

### A18. Rừng và cỏ: TODO, đã có sản phẩm

- **Bằng chứng:** `ForestKit.blend`, 3 cây, 2 rễ, 3 cỏ. `A18/01/thiet_lap_foliage.csv`, `danh_muc_kich_thuoc.csv`, `ue_v2/test_log.txt`: không cây nào có gốc cao hơn mặt đất, cỏ không va chạm. `ue_v2/P06.png` và `P10.png` thấy rõ đường và trảng cỏ được bao quanh.
- **Thiếu:** ảnh ngược sáng ở rừng và ở bìa rừng, xem đổi LOD khi chạy. Rễ đang tắt va chạm trong khi thẻ yêu cầu bật ở rễ lớn. Ảnh P06 trong lượt đi rất tối.
- **Việc tiếp theo:** chụp hai ảnh ngược sáng P06 và P10, quay một đoạn chạy qua rừng để xem LOD.
- **Cần UE:** có.

### A19. Bãi vũ khí: TODO, đã có sản phẩm

- **Bằng chứng:** `WeaponsField.blend`, 5 SM trong UE, `A19/01/placements.csv` (65 món, 58 vũ khí, 7 cọc). Món gần P14 nhất cách 710 cm nên vùng trống hơn 12 m. Đếm trong Blender thấy 42 đến 48 vũ khí. Tuyến không bị chặn.
- **Thiếu:** ảnh toàn đồng trong UE và số vũ khí đếm được trên ảnh đó; ảnh so vũ khí gỉ với kiếm đang cầm.
- **Việc tiếp theo:** chụp một ảnh toàn đồng 1920x1080 từ P14, có nhân vật cầm kiếm, rồi đếm.
- **Cần UE:** có.

### A20. Vật liệu môi trường: TODO, đã có sản phẩm

- **Bằng chứng:** `A20/01/sm_mi.csv`: 49 SM, 64 slot, slot nào cũng có MI trong UE; cổng có MI riêng. Rêu bám hốc và chân tường thấy ở `A21/01/route/P18_back.png`.
- **Thiếu:** không có tệp .spp môi trường vì texture sinh bằng script từ nguồn CC0. Thiếu ảnh gần và xa của cây và vũ khí, phép thử đổi rêu riêng cho cổng. Đá xây, đá và bùn còn thấy nhịp lặp khi xếp 3x3; trong cảnh chưa kiểm. Bài kiểm `b6` lượt 21:58 đạt 71/71 texture, 27/27 MI, 54/54 lưới, không còn cảnh báo.
- **Việc tiếp theo:** chụp ba cặp ảnh gần và xa (cổng, cây, vũ khí); chủ dự án xác nhận bỏ .spp môi trường.
- **Cần UE:** có.

### A21. Ánh sáng và không khí: TODO

- **Bằng chứng:** `A21/01/lan1`, `lan2` và `route`, ánh sáng tạm. P10 đã thấy hai tháp lệch và cổng.
- **Thiếu:** bảng thông số ánh sáng, năm cặp ảnh trước và sau, một đoạn chuyển cảnh liên tục. P06 của ba lượt sáng khác hẳn nhau, có thể do phơi sáng tự động. Nhân vật ở P10 gần như đen.
- **Việc tiếp theo:** chốt dải phơi sáng tự động, rồi quay liền từ P06 ra P10.
- **Cần UE:** có.

### A22. Âm thanh: TODO, đang được làm

- **Bằng chứng:** 38 tệp âm trong `../../audio`, `A22/01/pho_tong_hop.png`, `kiem_so.json`. Âm do script tổng hợp. Một agent khác đang làm nên tôi không thêm tệp vào thẻ này.
- **Thiếu:** `audio_sources.csv`, âm trong `/Game/DVK/Audio`, notify bước chân, chuyển vùng, clip có tiếng. Chưa ai nghe thử.
- **Việc tiếp theo:** lập `audio_sources.csv`, chủ dự án nghe duyệt, rồi nhập UE và gắn notify bước theo khung trong `anim_info.json` (Walk 0 và 14, Run 0 và 12).
- **Cần UE:** có.

### A23. Đóng gói: TODO

- **Bằng chứng:** chưa có.
- **Thiếu:** thư mục bản chạy, `build_manifest.json`, log đóng gói, ảnh khởi động. `GameDefaultMap` vẫn trỏ map khối thô và `DirectoriesToAlwaysCook` lấy cả `/Game/DVK`, tức gồm tài sản khối thô.
- **Việc tiếp theo:** đổi map mặc định sang `LV_DaoVongKiem_V2` và đóng gói thử một bản Development để lộ lỗi sớm.
- **Cần UE:** có.

### A24. Đo khung hình: TODO

- **Bằng chứng:** chưa có số hợp lệ. Mẫu đã đặt ở `A24/01/mau/` (ba CSV chỉ có tiêu đề và `cau_hinh_may.md`).
- **Thiếu:** ba CSV thật, `perf.json`, xác nhận máy đích. `DVKTestDriver.cpp` chưa ghi thời gian từng khung ra CSV.
- **Việc tiếp theo:** thêm chế độ ghi `frame_ms` 30 giây tại P06, P14, P18. Đo thử trên V2 ngay, không chờ A23.
- **Cần UE:** có, và bản đóng gói cho số chính thức.

### A25. Thử toàn bộ: TODO

- **Bằng chứng:** `A25/01/test_log.csv`, 14 bài đều NOT_RUN.
- **Thiếu:** toàn bộ, chờ A23.
- **Việc tiếp theo:** chạy T01 đến T14 trên bản đóng gói.
- **Cần UE:** có, bản đóng gói.

### A26. Bàn giao: TODO

- **Bằng chứng:** chưa có.
- **Thiếu:** toàn bộ, chờ A24 và A25.
- **Việc tiếp theo:** chưa làm được gì có ích trước A25.
- **Cần UE:** không.

## Việc còn thiếu, xếp theo mức chặn

| Hạng | Việc | Thẻ | Chặn trực tiếp | Cần UE |
|---|---|---|---|---|
| 1 | Làm trọn phép thử Painter sang UE hai lần | A03 | A07, A10, A11, A17, A18 | Có |
| 2 | Chốt lưới v004 theo bản rig, chạy lại bảng UV và bake | A06 | A08, A11, rồi A09 và A10 | Không |
| 3 | Ảnh va chạm và ảnh thấy biển trên V2 | A16 | A17, A18, A19 | Có |
| 4 | Sửa thước trượt chân, quay video, chụp cây xương, chốt clip Jump và SlashHeavy | A09, A10 | A12, A13, A14, A15 | Có |
| 5 | Ảnh kiếm trong tay có thước | A07 | A10, A11, A15, A19 | Có |
| 6 | Đo lại khung hình V2 khi máy rảnh, ở 1920x1080 | A24 | Quyết định cắt giảm ở A18, A20, A21 | Có |
| 7 | Chạy lại bài thử điều khiển và chém trên V2 | A14, A15 | A21, A22 | Có |
| 8 | Sáu ảnh nhân vật và phép thử nhập lại | A12 | A13 | Có |
| 9 | Ảnh toàn đồng, ảnh ngược sáng, ảnh gần và xa | A18, A19, A20 | A20, A21 | Có |
| 10 | Chốt ánh sáng và phơi sáng | A21 | A22 | Có |
| 11 | Nguồn âm, notify bước chân, nhập âm | A22 | A23 | Có |
| 12 | Đổi map mặc định và đóng gói | A23 | A24, A25 | Có |

**Chủ dự án cần xác nhận**, không cần làm thêm gì trước đó:

- Dùng C++ thay Blueprint (A14).
- Không có Sword.spp và .spp môi trường (A11, A20).
- Máy đích để đo khung hình (A24).

## Tệp tôi đã tạo trong lượt rà soát

- `A03/01/preset.md`
- `A04/01/`: report.md, route_asbuilt.csv, và bản chép ảnh, nhật ký từ `MOCK/ue`
- `A06/01/so_dinh_ban_rig_v3.csv`
- `A08/01/`: report.md, doi_xung.csv, tu_the_nghi_3_huong.png, và bản chép bones.csv, thu_khop.png từ `A09/01`
- `A10/01/chieu_cao.csv`
- `A11/01/bake_kiem.csv`
- `A12/01/slot_map.csv`
- `A14/01/anh_xa_ten.csv`
- `A16/01/ue_v2/route_asbuilt_v2.csv`
- `A17/01`, `A18/01`, `A19/01`: danh_muc_kich_thuoc.csv
- `A18/01/thiet_lap_foliage.csv`
- `A19/01/placements.csv`
- `A20/01/sm_mi.csv`
- `A24/01/mau/`
- `A25/01/test_log.csv`
- Thư mục `ue_v2/` trong A16, A17, A18, A19 là bản chép từ `A21/01/route`.
