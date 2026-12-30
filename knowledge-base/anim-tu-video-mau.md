---
name: anim-tu-video-mau
description: Dùng khi chỉ có VIDEO mẫu (không có clip FBX, GLB, mocap) và phải dựng đòn đánh cho nhân vật, nhất là vũ khí cầm hai tay. Từ khóa - RTMPose, MediaPipe, TTA, đọc xương từ video, 2D sang 3D, vòng lặp, IK hai tay, cổ tay vặn, khuỷu lật, tay xuyên người, tay bắt chéo, hướng lưỡi, vải Verlet, video xem thử, clip nhiều góc máy, khung 3D, dáng chân bành, bàn chân vặn, nhịp phụ, vai cứng, combo bấm nối.
tools: Python 3.12 (rtmlib, onnxruntime, opencv, numpy, scipy, Pillow), Blender 5.2 chạy nền, ffmpeg
---
# Dựng animation từ video mẫu

Chưng cất từ hai dự án, đều 25-12-2026:
- **Rìu** (``): hai video mẫu, một combo 3 đòn (đã bỏ) và một đòn vung lặp qua 7 bản. Phần từ đây tới "Nguồn" tính đường dẫn từ thư mục đó.
- **Giáo** (``): 6 video mẫu, combo 4 đòn bấm nối qua 16 bản, đi, chạy, né 4 hướng, cắm giáo nghỉ, và **đã vào Unreal**. Xem [Phần 2](#phần-2-combo-nhiều-đòn-từ-clip-nhiều-góc-máy-dự-án-giáo) ở cuối tệp; làm combo thì đọc phần đó trước.

 Đã có clip FBX hoặc GLB thì đọc [ghep-animation.md](ghep-animation.md), đừng đi đường này.

## Dùng khi nào
- Người dùng đưa video và bảo "làm giống thế này", không có dữ liệu xương.
- Vũ khí dài cầm hai tay: tay trượt trên cán, có lúc buông một tay.

**Giới hạn:** phần rìu mới tới video dựng từ Blender. Phần giáo đã chạy trong Unreal bản editor, chưa đóng gói.

## Tóm tắt
- **Cho người dùng duyệt phần đọc xương trước khi dựng.** Bản đầu dựng theo mắt nhìn, thân nghiêng 14° trong khi mẫu là 36°.
- **Máy nhận dáng chỉ là điểm khởi đầu.** Nhân vật mặc giáp, tối, nhòe: máy đúng 71% số đoạn ở video 1, chỉ khớp 27% số điểm ở video 2. Phần còn lại đặt tay.
- **Kiểm xem clip có lặp không.** Clip lặp thì gộp nhiều vòng thành một vòng sạch.
- **Một góc máy không cho chiều sâu.** Chiều sâu là ước lượng; phải nói rõ với người dùng.
- **Mỗi lời chê biến thành một phép đo.** "Tay xuyên người", "tay vắt chéo", "vặn bàn tay" đều có script riêng, chạy lại ở mọi bản sau.
- **Chọn khuỷu và cách nắm cho cả clip một lúc** bằng quy hoạch động, không chọn từng khung.
- **Làm mượt ít ở đỉnh đòn, nhiều ở chỗ khác.** Mượt đều thì mất lực.
- **Vải tính sau cùng**, trên thân đã được duyệt.

## Quy trình

### 1. Đọc video
1. Tách mọi khung. Tính ma trận sai khác giữa các khung (`tmp/xuong_b/D.npy`).
2. Bỏ khung lặp do quay màn hình. Video 1 có 65/208 khung lặp; video 2 có 51/174 (ngưỡng sai khác 0,25). Mốc trúng đòn vì thế có thể lệch khoảng 1 khung.
3. Tìm chu kỳ từ ma trận đó. Video 2 lặp mỗi 49,7 khung; các vòng rơi vào pha khác nhau nên gộp lại được 103 ảnh khác nhau cho một vòng.
4. Lập bảng pha: thủ thế, dồn lực, quét, trúng, theo đà, giữ, về. Ghi thêm chân nào trụ, tay nào còn nắm cán.

### 2. Nhận dáng 2D
- RTMPose-x (bộ khớp halpe26, chạy CPU) tốt hơn hẳn MediaPipe với nhân vật cách điệu: MediaPipe bỏ sót 57/208 khung.
- Chạy mỗi khung với 10 biến thể gamma và góc xoay (`tmp/xuong/tta.py`), rồi chọn đường liền mạch bằng Viterbi trên biến thể nhân hai khả năng đổi trái phải (`ghep.py`). Chia 4 phần song song, khoảng 8 phút cho 208 khung.
- Sửa tay theo khung khóa cho từng chi và cho cán vũ khí (`sua.py`). Video 2: 29 dáng khóa, còn lại nội suy.
- Vẽ đè xương lên hình gốc thành video, tốc độ thật rồi chậm 3 đến 4 lần, đoạn đoán vẽ nét đứt. Đưa người dùng duyệt.

### 3. Soi chỗ khuất bằng agent độc lập
Ba agent, mỗi agent một đoạn, cùng một bản hướng dẫn và khuôn JSON (`tmp/xuong/kiem/DOC.md`): khớp cần sửa, hai đầu cán, hướng lưỡi, vị trí nắm 0 đến 1, góc xoay hông và ngực, chiều sâu từng đoạn, chân trụ, độ chắc, ghi chú "cái gì bị che, suy ra thế nào".
- Đáng tiền: tìm ra tay phải khuất sau lưng lệch tới 223 px, một chân bị chép nhầm từ chân kia, lúc nào buông tay khỏi cán.
- Mỗi agent chỉ ghi tệp riêng, không sửa dữ liệu chung.

### 4. Nâng lên 3D
`tmp/xuong_b/giai3d.py`: bình phương tối thiểu trên 17 điểm mỗi khung, cả vòng một lúc (`scipy.optimize.least_squares`). Ràng buộc: hình chiếu khớp 2D, chiều dài xương theo nhân vật đích, góc máy nghiêng 25°, hai tay nằm trên cán, chân trụ đứng yên, khung cuối nối khung đầu. Khoảng 25 giây.
Các số chỉnh theo góp ý (độ cao tay, độ nghiêng, hướng cán, độ dạng chân) khai theo nhịp ở `tmp/vong/nang.py`.

### 5. Áp vào nhân vật
`anims/riu/script/combo_07_vong.py`, chạy trên rig có sẵn, dựng 3 vòng và lấy vòng giữa làm chuẩn để mép vòng khép kín. Hướng chi lấy từ 3D, tay chân giải IK, chân trụ khóa xuống đất.
- **Hướng lưỡi tính dày theo hướng bay**, đừng nội suy quaternion giữa vài khóa thưa: bản 2 cán lăn sai chiều, lưỡi lệch 145° so với hướng chém.
- **Tay nắm:** chọn góc ngón quanh cán và góc khuỷu **cùng lúc** cho cả vòng bằng quy hoạch động. Hàm phạt gồm xoắn cẳng tay, gập cổ tay, tay với không tới, chạm thân. Cho cán nằm chéo trong lòng bàn tay (tới 38°) thì cổ tay đỡ gập hẳn.
- **Mỗi tay một chiều nắm cố định** cho cả đòn. Đổi chiều giữa nhát chém là bàn tay lật 180°.
- **Chỗ buông và nắm lại** trộn trong vài khung, không đổi trong một khung.

### 6. Tạo lực
| Việc | Trước → sau |
|---|---|
| Ghìm lâu hơn rồi bung ngắn hơn | cú quét 7 → 5 khung |
| Tay gần thẳng, tầm với | 1,91 → 2,24 m |
| Đường mũi rìu | 9,25 → 10,35 m |
| Dạng chân thủ thế | thêm khoảng 24 cm |

Thêm: hông xoay trước, vai theo sau; trọng tâm thấp; đầu luôn nhìn mục tiêu; lưng cong mềm. Rồi mới tới nhòe chuyển động, tia lửa, rung máy. Hiệu ứng không cứu được dáng yếu.

### 7. Vải
`anims/riu/script/combo_10_vai.py`: mô phỏng Verlet 10 chuỗi xương (3 áo choàng, 7 váy), mỗi chuỗi 5 đốt, ghi đè khóa xoay của xương vải.
- 10 bước con mỗi khung, chạy 5 vòng tới khi ổn định, hòa đoạn cuối về vòng trước cho khép kín.
- Bám xương cha mạnh ở gốc, bằng 0 ở ngọn. Có gió từ lưỡi rìu, va chạm viên nang với thân, tay, chân, và sàn.
- Kết quả: mặt vải cắt chân 3.462 → 1.034, cắt thân 99 → 32 (cộng 17 khung). Mép vải lại chìm sàn sâu hơn: 9,9 → 14,1 cm.
- So với cách ở `ghep-animation.md` mục 9: nhanh hơn (cả đo khoảng 35 giây) nhưng va chạm chỉ là viên nang, chưa bằng lưới thật.

### 8. Cho xem
- Render một vòng 50 khung, chia 4 phần song song, khoảng 4 phút (`tmp/vong/ve_het.sh`). Ghép 4 vòng tốc độ thật cộng 1 vòng chậm 4 lần.
- Luôn kèm bản đặt cạnh video gốc, cùng nhịp.
- Có trang tiến trình tự cập nhật (`anims/riu/web/`). Người dùng xem bằng Chrome, không bằng Media Player.

## Công thức dùng lại

### Cặp mặt cắt nhau trên lưới đã biến dạng (`tmp/vong/xuyen.py`)
Đo trên lưới thật, không đo khoảng cách giữa hai xương.
```python
    for k in O: a, b = k.split('-'); O[k].append(len(B[a].overlap(B[b])))
```
`B` là `BVHTree.FromPolygons` của từng nhóm mặt (thân, đùi, tay trái, tay phải, cán) ở khung đang xét. Nhóm lấy theo xương nặng nhất của đỉnh, bỏ vật liệu vải.

### Hai tay bắt chéo (`tmp/vong/cheo.py`)
Chiếu vai, khuỷu, cổ tay lên mặt phẳng ngực rồi xem hai đường gấp khúc có cắt nhau.
```python
    c=lambda a,b,d:(b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]); return c(p,q,r)*c(p,q,s)<0 and c(r,s,p)*c(r,s,q)<0
```

### Tách xoắn cổ tay khỏi gập (`tmp/vong/cotay.py`)
`d` là phép quay bàn tay so với cẳng tay, đã trừ tư thế nghỉ; `ax` là trục bàn tay.
```python
        tw=math.degrees(2*math.atan2(V((d.x,d.y,d.z)).dot(ax),d.w)); tw=(tw+180)%360-180
```

### Đọc đường cong khóa ở Blender 5 (`tmp/vong/noi.py`)
Blender 5 xếp action theo lớp, `act.fcurves` có thể không còn.
```python
fcs=list(act.fcurves) if hasattr(act,'fcurves') else [f for l in act.layers for st in l.strips for cb in st.channelbags for f in cb.fcurves]
```

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Đặt dáng theo mắt nhìn video | Có video sau vài chục phút, nhưng thân quá thẳng, đòn nhẹ, chậm 1 đến 3 khung ở điểm trúng | Sai so với mẫu ở mọi pha | Chỉ để chốt nhịp và máy quay |
| MediaPipe | Bỏ sót 57/208 khung | Kém rõ so với RTMPose ở nhân vật cách điệu | Người thật, rõ mặt |
| Tin kết quả máy ở chỗ khuất | Tay trái giật, khuỷu lật | Mỗi khung đoán một kiểu | Không |
| Làm mượt đều cả clip | Tay hết giật nhưng xa mẫu hơn (13–18° → 20–28°) | Đánh đổi chấp nhận được, miễn đỉnh đòn vẫn sắc | - |
| Nội suy hướng cán giữa khóa thưa | Rìu vặn ngược ở nhát đầu | Slerp đi vòng sai | Không |
| Giữ cán ngang ngực sau cú quét | Hai tay vắt chéo 9 khung | Cho cán chỉ lui dọc hông trái, ngực xoay theo: còn 2 khung | Không |
| Chỉ đo góc gập cổ tay | Số đẹp mà nhìn vẫn vặn | Phải đo cả xoắn và bước quay mỗi khung | Không |
| Bật ràng buộc "tay sang bên" từ sớm | Cú quét dừng đột ngột (65 → 4 m/s trong 2 khung) | Dời sang sau đỉnh đòn 3 đến 4 khung | - |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Combo có 3 đòn hóa ra chỉ là một đòn lặp | Chưa tìm chu kỳ | Bước 1.3 trước khi lập bảng pha |
| Số đo không đổi dù đã sửa | Bước dựng hỏng, đang đo tệp cũ | Xóa tệp ra trước khi dựng, dừng ngay khi có lỗi |
| Dựng lại thân thì mất vải | Bước dựng tạo lại cả cảnh | Chạy bước vải sau cùng; giữ bản "thân đã duyệt" riêng |
| Sửa script rồi bị ghi đè | Script đó là tệp sinh ra (`combo_07_vong.py`, `giai3d.py`) | Sửa ở tệp sinh: `tao.py`, `va.py`, `nang.py` |
| Biến trùng tên trong mã sinh | Vá mã bằng thay chuỗi | Bọc trong hàm; `assert s.count(a)==1` trước mỗi lần thay |
| ffmpeg `drawtext` văng | Bản Windows thiếu fontconfig | Ghi chữ lên khung bằng Pillow |
| In tiếng Việt bị lỗi mã | stdout là cp1252 | `PYTHONIOENCODING=utf8` |
| Cả quy trình biến mất khi dọn `tmp/` | Mã và dữ liệu nằm lẫn với tệp nháp | Chép vào `script/` và `du-lieu/` ngay khi bản được duyệt |

## Cổng kiểm
Số của bản 7, đo lại 25-12-2026 trên `anims/riu/blender/Combo_v7.blend`, vòng chuẩn khung 50–99.

| Phép thử | Đạt được | Script | Bẫy của chính phép đo |
|---|---|---|---|
| Tay, cán cắt thân và đùi | 0/50 khung ở cả 6 cặp | `xuyen.py` | Không tính vải và hai tay chạm nhau |
| Hai tay bắt chéo | 2 khung (nhịp 24, 25) | `cheo.py` | Đo trên xương, không trên lưới |
| Cổ tay gập | phải ≤ 43°, trái ≤ 52° | `cotay.py` | Tính cả lúc tay đã buông cán |
| Cổ tay xoắn | trái ≤ 63°; **phải tới 128° ở nhịp 35** | `cotay.py` | Vượt ngưỡng 100° của `ghep-animation.md`. Người dùng đã duyệt bằng mắt, nhưng nên xem lại trước khi vào game |
| Khép vòng | hông và rìu lệch 0,0 cm | so khung 50 và 100 | Chỉ so vị trí, chưa so vận tốc |
| Lưỡi so với hướng bay | 4 đến 15° quanh đỉnh (đo ở bản 4) | `luoi.py` | Chỉ có nghĩa khi vũ khí đang nhanh |
| Vải cắt chân, thân | 1.034 và 32 mặt | `xuyenvai.py` | Mỗi 3 khung mới đo một lần |

Chạy các phép đo song song: khoảng 70 giây cho cả dựng lẫn kiểm.

## Lời chê đã gặp và phép đo tương ứng
| Người dùng nói | Đo gì |
|---|---|
| "Tay giật, rung lắc" | Góc quay và độ giật từng khung của tay so với ngực, `tmp/slash2/rung.py` |
| "Tay xuyên người" | `xuyen.py` |
| "Chưa có lực", "chưa vung mạnh" | Tốc độ và chiều dài đường đi của đầu rìu, `tam.py` |
| "Rìu vặn ngược" | Góc giữa lưỡi và hướng bay, `luoi.py` |
| "Tay vắt chéo" | `cheo.py` |
| "Vặn bàn tay" | `cotay.py`, kèm ảnh cận tay `cantay.sh` |

Sửa một lỗi hay sinh lỗi khác, nên chạy **cả bộ** đo sau mỗi lần sửa.

## Chưa giải quyết
- Rìu chưa xuất FBX, chưa vào Unreal. Rìu đang có khóa riêng trong không gian thế giới, không gắn vào xương; xem mục dưới.
- Vải còn cắt chân nhiều nhất ở nhịp 39, mép vải chìm sàn.
- Cổ tay phải xoắn quá 100° ở nhịp 32–36.
- Không có quãng tiến: đòn đứng tại chỗ, hông chỉ dao động 24 × 35 × 28 cm.

### Đưa vũ khí hai tay vào Unreal (đã kiểm với giáo)
Tay phải trượt trên cán và có lúc rời, nên không gắn cứng được: vị trí rìu so với tay phải thay đổi tới khoảng 1 m trong một vòng. Chép chuyển động của rìu sang xương vũ khí (`Sword_R` đã có trong rig), có cả khóa **vị trí**, và để retargeting mode là Animation như `ghep-animation.md` mục 8. Dự án giáo làm đúng cách này và chạy được: `game/script/u1_xuat.py`, hàm `lay()`. Nhớ tắt phần ép tay cầm kiếm trong C++ (`bTuck`).

## Nguồn
- `anims/riu/script/combo_01..10*.py`; bản lưu mã và dữ liệu của `tmp/`: `anims/riu/du-lieu/{vong,xuong,xuong_b,slash2}`.
- Cảnh đã duyệt: `anims/riu/blender/Combo_v6.blend` (thân), `Combo_v7.blend` (thêm vải).
- Video: `anims/riu/video/Don_vung_riu_set_v1..v7`, `Don_vung_so_voi_mau_v7.mp4`, `Phan_tich_xuong_axe.mp4`.
- Bàn giao dự án: `docs/riu/README.md`.

---

# Phần 2: combo nhiều đòn từ clip nhiều góc máy (dự án giáo)

Đường dẫn trong phần này tính từ gốc repo. Lệnh chạy lại ở `docs\01_QUY_TRINH.md` của dự án đó.

## Bài học đáng tiền nhất
1. **Tìm clip quay nhiều góc trước khi ngồi đoán chiều sâu.** Clip `spear slash new` diễn cùng một combo ba lần ở ba hướng. Ghép lại được khung xương 3D thật. Hai combo trước, dựng từ clip một góc, đều bị thay hẳn.
2. **Lấy dáng thẳng từ khung 3D, đừng gõ bảng dáng bằng tay.** Tay chỉ đặt mốc cho chỗ clip nhiễu, đổi tay cầm, và đoạn nối không có trong clip.
3. **Chỉnh tay cộng dồn làm hỏng dáng.** Người dùng bảo "trùng sâu hơn", rồi "hạ trọng tâm xuống chút". Mỗi lần tôi hạ hông và nới chân thêm; tới bản 15 chân sau bị kéo ngược 27 cm, hông 33 cm, thấp hơn gối. Người dùng gọi là "bành dị". Sửa bằng cách bỏ các phần cộng tay và đo lại với clip.
4. **Sau mỗi lần chỉnh tay phải so lại với clip ở cả ba góc, bản ẩn váy.** Váy che lỗi chân suốt 11 bản.
5. **Không bộ phận nào được đứng im.** Đo ra hai vai chưa từng cử động suốt combo mà không ai nói thành lời, chỉ thấy "cứng".

## Quy trình
### 1. Đọc và cho duyệt trước khi dựng
- Trang duyệt có: video vẽ đè xương, bảng cắt đòn, bản phác khung xương **bấm phím thử được**. Người dùng chốt cách cắt và nhịp ngay ở đó, chưa tốn công dựng.
- Cắt đòn ở khung mà người và vũ khí gần như dừng. Combo giáo: 78–104, 104–119, 119–142 (thường), 142–183 (mạnh), 183–210 (thu).
- Bỏ khung lặp do quay màn hình, bỏ đoạn người dùng không cần, trước khi nhận dáng.

### 2. Ghép nhiều góc thành 3D (`h1_nhan` → `h2_3d` → `h3_chot` → `h5_giao` → `h6_dl`)
1. RTMPose mỗi khung với 8 góc xoay ảnh, chọn chuỗi liền mạch bằng Viterbi.
2. Coi các lần diễn là các máy quay khác nhau của cùng động tác. Tìm cùng lúc: góc lệch, độ trễ, độ cao máy, tỉ lệ. Kết quả ở đây: lệch 65° và 136°, trễ 134 và 268 khung.
3. Mỗi khung thử 4 cách đổi trái phải của góc hai và ba, giữ cách có sai số chiếu nhỏ nhất. Rồi tam giác hóa bình phương tối thiểu có trọng số.
4. **Kiểm hướng ngực quay một chiều** qua cả đoạn xoay. Khung 3D từng bị xoay ngược ở 159–165, làm tay trông sai; sửa tay mãi không được vì lỗi nằm ở thân (`xoay_mach`).
5. Hướng vũ khí đo riêng từ ảnh, không suy từ hai bàn tay.
6. 216 khung ảnh thật thành 133 dáng 3D.

### 3. Dựng thân
- **Bảng chạm đất trước, hông sau.** Đọc từ clip chân nào, gối nào, tay nào chạm đất lúc nào. Neo các điểm đó rồi mới suy ra hông. Bản né đầu tiên bị chê nặng vì làm ngược lại.
- **Lưng lệch nhịp từng đốt** (`lung_mem`): lò xo nhẹ, đốt trên trễ hơn đốt dưới. Chia đều góc hông tới ngực cho mọi đốt cùng lúc thì lưng như tấm ván.
- **Nhịp phụ sau mỗi cú dừng** (`NHIP`, `nhip_than`): dao động tắt dần đi từ hông, ngực trễ 1,3 khung, đầu trễ 2,8 khung.
- **Xương đòn đi theo tay** (`vai_`): tay giơ cao thì nhấc vai, vươn tới thì đưa vai, trễ nhẹ.
- Tìm chỗ đứng im bằng `imlang.py`: in tốc độ góc từng khúc **so với khúc cha**, không phải so với thế giới.

### 4. Bàn chân (`h7_chan.py`)
Hướng bàn chân đọc từ video không tin được: từng lệch 180° so với gối. Giải cùng lúc ba ẩn mỗi khung: hướng mũi, độ nhấc gót, góc gối quanh trục hông tới cổ chân. Quy hoạch động cả clip, phạt khi vượt tầm khớp cổ chân, giữ mũi chân đã neo. Ngưỡng dùng để lọc: vặn quá 32°, lật quá 36°, xoay quá 58° mỗi khung.

### 5. Tay và vũ khí
- Phạt khuỷu theo **quãng đường khuỷu thật đi trong hệ ngực**, không theo góc quanh trục vai tới cổ tay.
- Mốc tay và hướng vũ khí đặt trong **hệ ngực**; thân đổi thì tay theo.
- **Đo khoảng cách lòng bàn tay tới trục cán.** Tốc độ xương không bắt được tay nắm hụt (từng hụt 7 cm lúc giáng).
- Muốn tay ôm được cán thì cẳng tay phải cắt ngang cán. Cẳng tay chạy song song thì ngón chỉ móc hờ.
- **Chọn dáng tay bằng ảnh cận nhiều góc của 3 tới 4 phương án cạnh nhau** (`thu.sh`, `ghepthu.py`), đừng chọn theo số đo nhỏ nhất.
- Làm mượt cổ tay thì tách độ vặn ra thành số thường rồi mượt. Mượt quaternion làm cẳng tay quay tắt qua 180°.
- Ngón mở **trước** rồi tay mới rời cán.
- Vũ khí dài thì mũi hay chọc sàn. Hàm chặn phải xoay quanh bàn tay và giữ hướng ngang, nếu không cán giật ngang.

### 6. Đòn giáng có lực
- Cạnh lưỡi phải đi trước, không phải mặt lưỡi: `lan_` điều khiển độ lăn quanh cán.
- Treo người trên đỉnh lâu hơn, ưỡn ngực, rồi rơi nhanh; vũ khí từ trên đầu xuống đất trong 2 khung.
- Cho mũi cắm hẳn vào nền (15 cm) và giữ. Hàm chặn sàn thông thường giữ mũi cách nền nên phải mở riêng cho cú này.
- Thân trên nhìn về mũi vũ khí, hai tay đưa ra xa thân.
- Chạm đất xong phải nảy nhẹ rồi lún, không đóng băng.
- Giữ thế lâu thì thân phải đuổi theo nhịp đòn; đuổi trúng chỗ clip đổi dáng thì đùi giật.

### 7. Nối đòn
- Giải cả chuỗi một lần rồi mới cắt thành clip: chỗ nối bên trong lệch 0,0°.
- Đoạn về thủ thế và đoạn vào đòn mạnh lấy dáng tay **đã sửa** ở khung cắt, không lấy dáng gốc của clip.
- So với clip kề ở mọi xương và cả vị trí vũ khí.

## Đi, chạy, né, nghỉ
- Tốc độ khớp chân đo từ chân trụ: đi 1,24 m/s, chạy 4,5 m/s. Khai đúng số này trong game.
- Hông và gối đi phải có nhịp; gối luôn khuỵu và hông đứng yên là "chân gượng".
- **Kiểm thế thủ của từng clip có cùng hướng không.** Clip đi quay thế thủ 40° so với clip né; dùng lẫn là chân sai cả bộ.
- Né: neo bàn chân, gối, tay chạm đất; thu chân về dưới hông rồi mới đứng.
- Thế nghỉ gồm bốn clip: vào, lặp, vươn vai, ra. Vươn vai bắt đầu và kết thúc đúng dáng lặp để chen vào được.

## Vòng làm việc nhanh
| Bước | Thời gian đã đo | Lệnh |
|---|---|---|
| Dựng cả combo | 20 tới 23 giây | `tmp/h7/dung.sh` |
| Dựng, đo tay, so clip ở khung chọn | khoảng 25 giây (lúc bộ dựng còn nhẹ) | `tmp/h7/vong.sh "khung,..."` |
| Dựng, so clip, đo chân, chỗ đứng im, va chạm | chưa bấm giờ riêng | `tmp/h7/v5.sh` |
| Mô phỏng vải | khoảng 145 giây | `t1_vai.py` |
| Render cả bộ, 5 tiến trình | khoảng 50 giây | `tmp/h7/rc2.sh` |

Render thử bằng **Workbench**: nhẹ GPU, đủ để duyệt động tác. Đặt ảnh nhân vật cạnh clip, cùng góc máy đã giải ở bước 2.

## Lời chê đã gặp và cách sửa (giáo)
| Người dùng nói | Nguyên nhân thật | Sửa và đo |
|---|---|---|
| "Giáo cầm ngược đầu, tay vẹo" | Đoán chiều sâu từ một góc | Đọc bóng trên sàn; sau này dùng 3 góc |
| "Hai chân ăn vào nhau" | Đo xương, không đo lưới | Va chạm lưới từng cặp (`va.py`), hông quay riêng với ngực |
| "Chân gượng", "dash quá ngu" | Hông trước, chân sau; sai hướng thế thủ | Bảng chạm đất trước |
| "Tay giáp chưa xoay đúng mẫu" | Thân xoay ngược | Kiểm hướng ngực trước |
| "Chưa trùng sâu, chưa đập xuống đất" | Hàm chặn sàn; hông bị làm mượt | Mở riêng cho cú giáng (`CAM`, `GH`) |
| "Lưng hơi cứng" | Các đốt quay cùng lúc | `lung_mem` |
| "Phải bổ bằng cạnh giáo", "không lực" | Không ai điều khiển độ lăn | `lan_`, hướng người theo mũi giáo |
| "Khuỷu chìa ra ngoài", "bàn tay cầm chưa chuẩn" | Chọn theo số lệch cán | So ảnh cận vài phương án |
| "Bàn chân vặn vẹo" | Hướng bàn chân độc lập với gối | `h7_chan.py` |
| "Chân bành dị" | Chỉnh tay cộng dồn | Bỏ phần cộng tay, đo lại với clip |
| "Phải có nhịp ở các bộ phận khác" | Vai đứng im, giữ thế thì đóng băng | `NHIP`, `vai_`, `imlang.py` |
| "Váy phải mềm, bay hơn" | Từng dải riêng, không trễ | [vai-mo-phong-tren-xuong.md](vai-mo-phong-tren-xuong.md) |

## Chưa giải quyết (giáo)
- Đòn 4 khung 164,5 tới 169: bàn tay sau chưa kịp xoay theo cán, lệch tới 84° trong một nửa khung.
- Lúc giữ thế giáng, thân còn thẳng hơn mẫu.
- Cán lướt qua thân 1 tới 2 khung lúc bay.
- Chưa có nhảy, trúng đòn, đỡ, ngã, đánh khi đang chạy.

## Nguồn (giáo)
`anims/giao/script/` (bảng tên tệp ở `docs/giao/02_TAI_SAN.md`), bộ đo và dữ liệu đọc clip ở `anims/giao/du-lieu/`.
