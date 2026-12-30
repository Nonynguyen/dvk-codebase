# L08, 15 món nhìn gần làm lại bằng Substance Painter

Painter 9.1.1, dự án `models/moi-truong/painter/Lang_Hero<Bộ>.spp`. Script `models/moi-truong/script/l13_*`. Chưa chạy Unreal.

| Bộ (2048) | Món | Điểm ảnh mỗi mét ở mặt nhìn thấy |
|---|---|---|
| `T_LangHeroGo` | ThungRuou, ThungGo, Ban, GheDau, GheNguyen | 465 |
| `T_LangHeroKimLoaiGom` | De, NoiGang, ChumNuoc, BinhGom, BanTho | 575 |
| `T_LangHeroVaiDa` | BaoTai, YenNgua, KhienVo, BienHieu | 750 |
| `T_LangHeroThuyen` | Thuyen | 234 |

Thuyền tách thành bộ riêng, thay cho bộ `Nhan` đã đề nghị: vỏ và lòng thuyền rộng hơn 90 m², để chung thì món khác bị nhòe.

## Làm trong Painter
- Bake normal, world space normal, AO, curvature, position từ lưới nhiều tam giác, ghép theo tên từng mảnh.
- Các lớp fill có mask, dựng bằng cách điều khiển giao diện Painter (bản này không có API lớp). Mask Editor đọc curvature, AO, hướng mặt đã bake, nhân với grunge có sẵn của Painter: mòn cạnh, bẩn khe, bụi mặt trên, gỉ loang, sắt hở, sơn bong, rêu, vệt nước, cháy xém, tro.
- Xuất BC, N (DirectX), ORM.

## Không làm trong Painter
- Màu và normal nền: lấy từ texture làng và `T_Rock` đang dùng, trải lại bằng numpy (`l13_mat_na.py`). Không có tài nguyên tải mới.
- Ảnh vùng: chất liệu nào ở đâu, chỗ cháy, dấu nung, vết dao, vết nứt, sáp. Tính bằng numpy theo tọa độ thật, đưa vào làm mask của lớp; generator nhân lên trên.
- Lưới nhiều tam giác dựng trong Blender: thớ, nứt, lõm, mẻ cạnh, đầu đinh.
- Smart mask, smart material không dùng: kéo thả từ kệ vào lớp qua Qt không được nhận.

## Chi tiết riêng
Thùng rượu: dấu nung ba khía, vệt rượu dưới vòi. Thùng gỗ: góc cháy thành than, vết nạy. Bàn: vết dao, vòng cốc, sáp. Ghế đẩu: mặt lõm, bảy vạch đếm. Ghế nguyện: hoa sáu cánh, sáp chảy. Đe: lõm búa, lỗ vuông. Nồi: gờ đúc, muội đáy. Chum: vết nứt vá ghim, dải sóng. Bình: men loang, mẻ miệng. Bàn thờ: vòng tia khắc, góc vỡ. Bao tải: miếng vá, sọc dệt. Yên: đường chỉ, chỗ ngồi bóng. Khiên: hai màu, vết chém. Biển hiệu: viền và vòng sơn bong, không chữ. Thuyền: hắc ín dưới mực nước, vòng xoắn ở mũi, hà bám, đinh gỉ.

## Bảng MI đề nghị (vật liệu gốc `M_Lang`, slot `M_LangHero<Bộ>` -> `MI_LangHero<Bộ>`)
Texture: BC, N, ORM của bộ; `Than_*` = `T_LangGoChay`, `Reu_*` = `T_Moss` như các MI khác.

| Tham số | Go | KimLoaiGom | VaiDa | Thuyen |
|---|---|---|---|---|
| Tint | .85 .85 .85 | .9 .9 .9 | 1 1 1 | .9 .9 .9 |
| BurnAmount, ThanHinh, SootAmount, MossAmount | 0 | 0 | 0 | 0 |
| VarAmount | .10 | .06 | .06 | .10 |
| Wetness | .30 | .25 | .15 | .40 |
| AOVaoMau | .25 | .25 | .25 | .25 |

Tint là ước lượng từ ảnh Blender (gỗ mới sáng hơn bản cũ), chưa thử trong Unreal. Màu đỉnh: R = G = 0, B = 1, A ngẫu nhiên theo mảnh. Lưới ở `fbx/VillageHero/`, trùng tên bản cũ trong `fbx/VillageProps/`: khi nhập phải thay bản cũ, không để hai bản cùng tên.

## Kiểm
Nhập lại FBX bằng Blender, số liệu ở `kiem.json`. Ảnh ở `anh/bo_*.jpg`, so cũ và mới: `anh/ThungRuou.jpg`.
- 15/15 đúng tên, đúng một slot, UCX trùng bản cũ, hộp bao lệch tối đa 0,005 cm. Tam giác: món lớn tối đa 6.488, món nhỏ tối đa 1.408.
- Bao lồi lệch tối đa 0,43 cm ở 14 món. **BaoTai lệch 0,62 cm, quá ngưỡng 0,5**, vì chia lưới dày hơn cho tròn; món này không có UCX.
- UV trong 0..1; số điểm ảnh bị chồng ở bốn bộ: Go 0, KimLoaiGom 0, VaiDa 0, Thuyen 3 trên hơn 2 triệu.
- Đủ 12 texture PNG 2048, không ảnh nào đen hay trống. BC trung bình sRGB từ 76 đến 97 (kênh lục).

## Chưa đạt, chưa kiểm
- Chưa nhập Unreal: chưa xem với `M_Lang`, ánh sáng thật, tốc độ, bộ nhớ.
- Theo yêu cầu làm gọn, mỗi bộ chỉ xem một ảnh tổng; riêng thuyền xem hai mạn. Không soi từng món, từng mặt.
- Mặt đá, gỗ của bộ mới ít điểm ảnh hơn texture lặp cũ (1.024 mỗi mét); thuyền thấp nhất nên đứng sát sẽ mờ. Cần nét hơn thì mở `.spp` xuất 4096, nhưng ảnh nền và ảnh vùng vẫn là 2048.
- Vòng xoắn ở mũi thuyền gần như không thấy trong ảnh; hắc ín chỉ còn vệt. Sơn của khiên, biển hiệu, thuyền bong nhiều, nhìn ảnh ước còn chưa tới một phần ba.
- Góc vỡ của bàn thờ hơi ngả hồng so với đá.
- Chưa chạy `graphify update .` vì `graphify-out` nằm ngoài phần được ghi.

## Chạy lại
Đặt `DVK_TAM` là một thư mục tạm, `PYTHONPATH` trỏ tới `src` của SubstancePainterMCP.
1. Blender: `l13_luoi.py -- <bộ> thap cao`
2. `python l13_mat_na.py <bộ>`
3. Mở Painter với `--enable-remote-scripting`, rồi `python l13_spp.py <bộ> tao`, `python l13_spp.py <bộ> lop`
4. Blender: `l13_kiem.py`, `l13_xem.py -- <bộ>`

`l13_spp.py` tự chờ khi có khóa `canh` hoặc `BUILD` lúc dựng lớp. Lưới nhiều tam giác không giữ lại (dựng lại bằng bước 1).
