# U1, FPS rừng, lần 01 (24-12-2026)

**Kết quả:** với cấu hình B1, lượt đi thật P01–P10 đạt trung bình 9,8 ms, p95 11,9 ms. Mốc gốc A1 là 14,6 / 19,2 ms. B1 mới đo một lượt và không có mốc gốc sạch nào đo sau nó.

B1 gồm hai thay đổi:

1. `shadow_cache_invalidation_behavior = RIGID` ở 6 component: SM_Tree_A, B, C và SM_TreeBG_A, B, C.
2. `r.Shadow.Virtual.ResolutionLodBiasDirectional` từ -1,5 (mức Epic) thành -0,5.

## Đi thật P01–P10 (bài -DVKTest, 118,6 s, 180 cm/s)

| Lượt | Giờ | Cấu hình | Khung TB | Khung p95 | GPU TB | ShadowDepths TB |
|---|---|---|---|---|---|---|
| gốc 0 | 00:27 | AUTO, -1,5 | 14,7 | 19,6 | 14,37 | 6,74 |
| A1 | 00:53 | AUTO, -1,5 | 14,6 | 19,2 | 14,25 | 6,71 |
| B1 | 00:57 | RIGID, -0,5 | 9,8 | 11,9 | 9,31 | 1,17 |
| A2 | 01:01 | -0,5, cây AUTO (suy ra) | 11,8 | 14,0 | 11,37 | 3,76 |

**A2 không phải mốc gốc.** Log A2 ghi `Value remains '-0.5'`: ini vừa được sửa trước khi lượt này chạy, và giá trị ini thắng mức Epic. Đây là ca chỉ đổi độ nét bóng. Cây còn AUTO là suy ra từ giờ tệp (map dựng 00:59, script RIGID sửa 01:03), không đọc trực tiếp. Số cỏ trong map ở A2 nhiều hơn A1 và B1 khoảng 1%.

Theo các lượt đơn này, đổi độ nét bóng giảm p95 khoảng 5,2 ms, thêm RIGID giảm khoảng 2,1 ms nữa.

## Nguyên nhân

- Khung chậm do GPU. Ở gốc 0, trong 5% khung chậm nhất ShadowDepths là 11,85 ms so với 6,74 ms trung bình; các lượt vẽ khác gần như không đổi. Game thread khoảng 2,9 ms.
- Không phải giật nạp shader: gốc 0 chỉ có 2 khung trên 25 ms. Khung lẻ dài nhất vẫn còn ở B1 (33,7 ms), chưa tìm nguyên nhân.
- Chỗ nặng nhất là quãng 147–190 m (P07 đến quá P08), không phải P06. ProfileGPU ở đó: bóng của lưới không Nanite 9,55 ms trong 10,21 ms ShadowDepths. Ở P06: 4,52 trong 5,09 ms.
- Giải thích khớp số đo và mã nguồn: gió (WPO) làm bóng cây bị vẽ lại mỗi khung; RIGID cho bóng vào bộ nhớ đệm.

## Từng thay đổi, đo tại điểm nóng (P07 + 10 m)

Chênh thời gian GPU (ms) so với trung bình ba mốc gốc cùng lượt. Đứng yên 2,5 s, đi 7 s.

| Thay đổi | Đứng | Đi |
|---|---|---|
| Bóng cây RIGID | -8,40 | -7,38 |
| Tắt gió cây từ 40 m (đang 120) | -8,50 | -7,02 |
| Độ nét bóng 0 | -6,40 | -7,69 |
| Cây nền không đổ bóng | -1,66 | -2,84 |
| Tỉ lệ dựng hình 67% (đang 73) | -2,19 | -1,88 |
| TSR history 100 (đang 200) | -0,78 | -0,59 |
| Ô sương 16 (đang 8) | -0,59 | -0,45 |
| Tia bóng 4 (đang 8) | -0,52 | -0,29 |
| Tắt gió cỏ từ 25 m (đang 50) | +0,03 | -0,43 |
| Cỏ vẽ tới 70 m (đang 110) | +0,17 | +1,09 |
| Ngưỡng vật đổ bóng 0,04 | +0,02 | -0,28 |
| Bỏ lưới thường khỏi trang bóng thô | -0,39 | 0,00 |
| Ép LOD1 cho bóng | +0,26 | -0,13 |
| Lumen probe 24 (đang 16) | +0,04 | -0,16 |
| Lumen không dò SDF từng lưới | -0,11 | +0,09 |
| RIGID + độ nét -0,5 | -9,24 | -9,31 |
| Gió 40 m + độ nét -0,5 | -5,76 | -5,80 |
| Gió 40 m + độ nét 0 | -5,43 | -6,67 |
| Gió 25 m | -8,11 | -6,41 |
| Gió 25 m + độ nét -0,5 | -9,14 | -9,28 |

Mốc gốc trong một lượt lệch tối đa gần 1 ms, nên chênh dưới 1 ms coi là chưa phân biệt được với nhiễu. Hardware RT đang tắt (`r.RayTracing 0`) nên không thử.

## Điều kiện đo

- RTX 3080, i5-14400F, UE 5.9 editor `-game -RenderOffscreen`, 1920x1080, tỉ lệ dựng hình 73% rồi TSR, mức Epic, VSync 0. Không phải bản đóng gói.
- Máy có Blender và tiến trình khác chạy cùng. CPU toàn máy trung bình: A1 38%, B1 46%, A2 40%.
- Ở A1, B1, A2, tiến trình UE được tắt EcoQoS và đặt ưu tiên Above Normal; gốc 0 thì không.
- Ở các lượt thử từng thay đổi, luồng CPU có lúc chậm gần gấp đôi, làm thời gian khung sai lệch, nên bảng trên dùng thời gian GPU. Nguyên nhân chưa xác định.
- Map được dựng lại giữa các lượt thử; mỗi thay đổi chỉ so với mốc gốc cùng lượt.

## Ảnh

`truoc_sau.jpg` (P03, P06, P10) và `cat_1_1.jpg`: lá không thưa đi, vệt nắng và viền bóng trên đất gần như giữ nguyên. Ở P03, sương ấm trong lòng rừng tối giảm, ảnh tối hơn 2,8/255; gốc chụp lại chỉ lệch 0,5. Bốn cấu hình được chụp đều có đổi độ nét bóng nên nghi do biến này, chưa tách riêng.

## Chưa thử

- P10–P18 với B1; lặp lại B1; mốc gốc sạch sau B1.
- Nhấp nháy khi chuyển động: chưa đo, chỉ xem ảnh tĩnh.
- RIGID lưu trong map: tôi chỉ đặt lúc chạy, chưa đo map đã lưu.
- Bản đóng gói.

Số liệu: `so_do/`, `*_P01_P10/`. Bộ đo và log: `pipeline/a12/fps/`.
