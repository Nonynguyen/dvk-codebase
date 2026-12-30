# A10 / full / 23-12-2026: nhân vật hoàn chỉnh trên rig cuối

- Trạng thái: cảnh và script render dùng được. Tóc rơi còn xuyên cổ áo và cổ. Chưa thử trong UE, không đề nghị PASS.
- Đầu vào: Thu_v2/SK_NuHiepSi.fbx (142 xương), Knight_Hair.blend, SM_KiemVong.fbx, SM_Crown, SM_EarFeather, texture trong Export/Textures. Clip thử là bản CŨ trong Thu_v2/Anim.
- Đầu ra: models/nhan-vat/blender/Knight_Full.blend, anims/kiem/script/a10_full_render.py, AS_Walk.mp4, AS_Run.mp4, AS_Slash.mp4, kiem.json và ảnh trong thư mục này.

## Cách chạy
`BL` = blender.exe 5.2 `-b --factory-startup --disable-autoexec`

| Việc | Lệnh |
|---|---|
| Render | `BL Knight_Full.blend --python-exit-code 1 -P a10_full_render.py -- <thư mục clip> <tên clip> <ra.mp4> [960x540] [play_rate]` |
| Đo và chụp khung xấu nhất | `BL Knight_Full.blend --python-exit-code 1 -P a10_full_render.py -- kiem <thư mục clip> Walk,Run,Slash <thư mục ra>` |
| Dựng lại khi rig, tóc hay kiếm đổi | `BL --python-exit-code 1 -P a10_full_render.py -- dung [SK_NuHiepSi.fbx]` |

- FBX chỉ có clip không mang tư thế nghỉ. Script chép tư thế cục bộ so với xương cha, như UE. Clip thiếu xương vẫn chạy và in cảnh báo; đã thử với clip Walk 74 xương (váy, khăn, xích khi đó đứng yên theo xương cha).
- play_rate đổi tốc độ khung hình của video, không nội suy. Đã thử 1,2 với Idle.
- Clip không lặp chiếu hai lượt. Sàn của clip không lặp tự bám chân, KHÔNG dùng để xét trượt chân. Sàn của clip lặp trôi đều nên xét được bằng mắt.

## Phép thử

| Phép thử | Mong đợi | Thực tế | Kết quả |
|---|---|---|---|
| Thời gian render, 960x540 mỗi góc | dưới 120 s | Walk 16 s, Run 12 s, Slash 24 s; Idle 7 s (lấy cách khung, 480x270) 50 s | Đạt |
| Tư thế nghỉ so a11_full.py, 5 góc, ẩn kiếm | trùng | lệch trung bình 0,10-0,28/255; điểm ảnh lệch quá 16/255: 0,02-0,08% | Đạt |
| Texture và vật liệu | không thiếu | 27 texture và 1 HDRI đều nạp được, không slot trống | Đạt |
| Tóc khớp SM_Hair.fbx gắn head, transform 0 | trùng | lệch 0,0005 mm | Đạt |
| Kiếm so xương Sword_R | 0 | tối đa 0,0002 mm | Đạt |
| Mắt, lông mi so xương head | 0 | 0,0 mm ở 5 clip; khớp đủ 1404 đỉnh lông mi | Đạt |
| Tay ôm cán, Walk, Run, SlashMove | không hở, lún ít | chạm cán, lún tối đa 1,8 mm, ôm 210 độ trở lên | Đạt |
| Tay ôm cán, Slash | không hở | lún tối đa 2,3 mm; khung 1-5, 7, 40, 42-46 ôm dưới 180 độ, hở tới 7,8 mm. Clip cũ bắt đầu và kết thúc ở dáng chống kiếm rồi đổi chỗ nắm | Chưa đạt, do clip |
| Tóc với cổ, cổ áo | không xuyên | có xuyên, xem bảng dưới | **Lỗi** |
| Tóc với vai giáp | không xuyên | Run 3/21 khung, sâu 0,6 mm; bốn clip kia 0 | Gần đạt |
| Tóc với khăn, giáp ngực, da mặt (thêm so lúc nghỉ) | 0 | 0 ở 5 clip | Đạt |
| Màu video | khớp a11_full.py, không cháy | dùng nguyên đèn, HDRI và tone của a11; điểm ảnh cháy trắng khoảng 0,001% ở 4 khung đo | Đạt |

Đo mọi khung của Walk, Run, Slash, SlashMove; Idle đo 1/3 số khung. Ngưỡng chạm của góc ôm là 4 mm.

### Khoảng cách nhỏ nhất từ kiếm tới sàn
| Clip | cm | Khung |
|---|---|---|
| Walk | 20,9 | 21 |
| Run | 55,7 | 11 |
| SlashMove | 27,5 | 1 |
| Slash, Idle | 0,4 (dáng chống kiếm) | 1 |

Trong video Walk, mũi kiếm trông như sát sàn là do phối cảnh.

### Tóc xuyên cổ và cổ áo
Lúc nghỉ: 0 cặp mặt cắt nhau. "Cứng" là thử cho toàn bộ tóc đi theo xương head, bỏ chuyển động của lọn.

| Clip | Cổ áo: khung có cắt, sâu nhất | Cổ, vai, lưng: khung có cắt, sâu nhất | Cổ áo, tóc cứng | Cổ, tóc cứng |
|---|---|---|---|---|
| Walk | 27/27; 8,2 mm | 8/27; 1,8 mm | 2,6 mm | 0 |
| Run | 21/21; 22,7 mm | 19/21; 17,5 mm | 1,1 mm | 0 |
| SlashMove | 15/33; 25,1 mm | 8/33; 25,9 mm | 6,7 mm | 0 |
| Slash | 26/46; 31,2 mm | 26/46; 26,5 mm | 19,7 mm | 20,6 mm |
| Idle | 71/71; 20,5 mm | 49/71; 19,9 mm | 21,6 mm | 24,5 mm |

Độ sâu là ước lượng theo mặt gần nhất; số khung có cắt là đo giao mặt thật. Nhìn bằng mắt ở khung sâu nhất: chỉ các lọn mảnh hai bên mặt chìm một đoạn vào cổ áo. Búi và bím không thấy xuyên.

## Lỗi và track phụ trách
1. **A09 (a09_secondary.py):** lọn hair_lock_l, hair_lock_r đưa vào cổ và cổ áo ở Walk, Run, SlashMove. Tóc cứng gần như hết xuyên, nên lỗi nằm ở chuyển động phụ: cần va chạm lọn với cổ, cổ áo và xích lưng.
2. **A10 (clip cũ Slash, Idle):** đầu cúi, quay làm lọn chìm khoảng 20 mm kể cả khi tóc cứng. Đo lại với clip mới, vẫn cần va chạm ở mục 1.
3. **A10 (Slash cũ):** tay rời cán khi đổi chỗ nắm, các khung nêu trên.
4. **A13 và người ráp UE:** SM_Hair.fbx không có trọng số, nên gắn đúng READY.txt thì lọn sẽ đứng cứng trong UE. Cảnh này dùng trọng số trong Knight_Hair.blend. Cần quyết định có xuất tóc dạng skeletal không.
5. Vương miện và lông vũ vẫn lấy từ models/nhan-vat/fbx/PhuKien, vật liệu màu trơn như a11_full.py.

## Chưa làm được
- Góc 3/4 giữ người cao khoảng 81% khung ở Walk, Run, Idle. Slash tự lùi còn khoảng 55% để kiếm giơ cao 3,1 m không bị cắt. Góc camera chơi vẫn cắt mũi kiếm ở đoạn đó.
- Chưa thử clip mới, chưa thử UE.

## Ảnh
- nghi_a11_vs_full_vs_lech_truoc.png, _dau.png: trái là a11_full, giữa là Knight_Full, phải là độ lệch nhân 3.
- khung_mau.png: khung trích từ ba video. AS_*_toc_khung*.png, AS_*_tay_khung*.png: khung xấu nhất của tóc và tay.
