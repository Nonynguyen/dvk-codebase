# A22 / 01 / 2026-12-23

- Trạng thái: CHƯA đạt, chưa đánh PASS. Xong phần làm được ngoài UE; đã nhập 38 âm vào UE. Chưa ai nghe, chưa chạy thử âm trong game. Thực hiện: agent track Âm thanh.
- Đầu vào: models/nhan-vat/fbx/V3 (anim_info.json và 17 clip, ngày 23-12; Combo2, Combo3, Combo5, IdleToPlant, PlantToIdle là bản sau 22:27), heightfield.json, placements_island.json, route.csv. Công cụ: Python 3.12 (numpy 2.5.5, scipy 1.18.1), Blender 5.2.2 chạy nền chỉ để đọc FBX, MSVC 14.44 kiểm cú pháp, UE 5.9 nhập (người điều phối chạy).
- Đã lưu: audio (38 WAV, audio.json, events.json, audio_sources.csv), audio/_nguon (script và mã C++ đề xuất), pipeline/ue_final/b7_am_thanh.py, /Game/DVK/V2/Audio (38 SoundWave, SA_NhanVat, 4 SC_*).
- Nguồn ngoài: không có. Mọi âm sinh bằng mã, không dùng bản thu, không tải về. Từng tệp: audio/audio_sources.csv.
- Quay lại: tao_am.py có hạt giống cố định, chạy lại hai lần cho 38 WAV trùng từng byte. Trong UE, xóa thư mục Content/DVK/V2/Audio.
- Bỏ theo yêu cầu: tiếng gắng sức của nhân vật.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Định dạng | 48 kHz, 16 bit; nền stereo, còn lại mono | đúng cả 38 | Đạt | kiem_so.json |
| Đỉnh thật | dưới -1 dBTP | cao nhất -3,0 | Đạt | audio/audio.json |
| DC | dưới 3e-4 | lớn nhất 1,1e-6 | Đạt | audio/audio.json |
| Mép vòng lặp, sai số dự báo tuyến tính | dưới p99,5 của thân tệp | sóng 2,85 / 4,29; gió 1,45 / 4,39; lá 3,63 / 7,47; giọt 3,14 / 4,99 | Đạt | kiem_so.json |
| Đối chứng: cắt lệch 100 chỗ mỗi nền | phép thử phải phát hiện | sóng 92, gió 100, lá 63, giọt 87 | Đạt, yếu hơn với nền lá | kiem_so.json |
| Biến thể khác nhau | tương quan dưới 0,85; phổ lệch trên 2 dB | cao nhất 0,44; ít nhất 3,35 dB | Đạt | kiem_so.json |
| Trọng tâm phổ | trong khoảng đặt trước cho từng nhóm | đúng cả 38 | Đạt | kiem_so.json, pho_tong_hop.png |
| Thời điểm chém so với mũi kiếm đo từ FBX | trùng notify | Slash, SlashMove: notify khung 14, đo 14,75; SlashHeavy: 39, đo 38,75; Combo1: 12, đo 11,75; Combo3: 10, đo 10,75; Combo4: 8, đo 7,75; Combo5: 12, đo 10,75 | Lệch tối đa 42 ms (Combo5); Combo2 xem Vấn đề | audio/events.json, mục doi_chieu |
| Nhập UE (b7) | 38 âm, 0 lỗi | 38 mới, 0 cảnh báo, 0 lỗi, 2,4 s | Đạt | pipeline/ue_final/ket_qua/b7_am_thanh.json |
| Chất lượng nghe | người nghe duyệt | chưa làm | Chưa kiểm | |
| Chuyển vùng êm, hai chiều | nghe không thấy bậc | chưa làm | Chưa kiểm | |
| Bước khớp chân, đứng yên không có bước | nghe và xem | chưa làm | Chưa kiểm | |
| Một tiếng vút cho một nhát, ngắt trước đỉnh thì tắt | Whooshes khớp số nhát | chưa làm | Chưa kiểm | |

## Danh sách mốc phát âm

Toàn bộ ở audio/events.json: 99 sự kiện cho 15 clip, 19 lấy từ anim_info.json, 80 ước lượng (uoc_luong = true). AS_Idle và AS_IdlePlant không có sự kiện.

Âm không dùng AnimNotify của UE, trừ mốc đỉnh chém SlashPeak đã có từ A15 và vẫn chỉ để đếm:

- AS_Walk, AS_Run: node Locomotion tự lấy tư thế nên notify trong hai clip này không phát. Bước chân tính từ Phase, trái ở 0, phải ở 0,5.
- Các clip khác: FDVKAudio đọc vị trí montage. Tiếng vút gọi sớm 0,12 s (nhẹ) hoặc 0,17 s (mạnh) để đỉnh âm rơi đúng đỉnh chém.

Jump và SlashHeavy đã đổi FBX lúc 22:02 nên các bước chân của hai clip này được đo lại; mốc trong DVKAudioTable.inl đổi theo.

Chuỗi AS_Combo1 đến AS_Combo5 có 43 sự kiện. Mỗi clip đúng một nhát theo anim_info: đòn 1 và 3 vút nhẹ; 2, 4 và 5 vút mạnh. Tiếng vút và tiếng giáp hãm tay của cả năm đòn đều phát trước khung_noi, nên nối sớm vẫn nghe đủ; các bước thu chân về thế đứng nằm sau khung_noi (sau_khung_noi = true).

## Thay đổi theo vùng

Bốn nền 2D phát liên tục, âm lượng nội suy theo 18 điểm tuyến, tính từ khoảng cách tới biển và số cây trong 22 m. Số đủ ở audio.json, mục vung.

| Điểm | Sóng | Gió | Lá | Giọt | Bước mặc định |
|---|---|---|---|---|---|
| P01 bờ đá | 0,99 | 0,58 | 0,62 | 0,74 | đá |
| P06 rừng | 0,31 | 0,30 | 1,00 | 1,00 | đất |
| P10 bìa rừng | 0,08 | 0,30 | 1,00 | 1,00 | đất |
| P14 đồng gươm | 0,08 | 0,99 | 0,07 | 0,36 | cỏ |
| P18 sân cổng | 0,08 | 1,00 | 0,06 | 0,35 | đá |

Mặt nền: đọc Physical Material trước (Surface 1 đất, 2 đá, 3 cỏ). Dự án chưa gán cái nào nên hiện dùng tên lưới, rồi tới vùng.

## Vấn đề còn lại

- Tiếng cần nghe trước: tiếng nhép của bước đất, vòng xích (dễ nghe như chuông nhỏ), nhịp sóng có lộ vòng lặp không, âm lượng gợi ý (chọn trên giấy).
- AS_Combo2 là nhát đâm, đỉnh ở khung 7 theo anim_info; mũi kiếm khi đó khoảng 15 m/s, chậm hơn nhát chém (39 đến 56 m/s). Tiếng dùng bậc vút mạnh theo ý chủ dự án. Cần nghe xem có hợp với cú đâm không.
- Sóng là nền 2D, không nghe được hướng biển khi xoay camera.
- AS_IdleToPlant, AS_PlantToIdle: mũi kiếm đo dưới 1 cm từ khung 16,5 (anim_info 17) và trên 1 cm từ khung 14 (anim_info 13).
- C++: bản trong _nguon/cpp_de_xuat qua kiểm cú pháp; hành vi trong game chưa thử.
- Phiếu còn đòi clip có tiếng và lần đi liền P01 đến P18; cần UE và người nghe.

## Bước kế

1. Chép DVKAudioTable.inl sang Source rồi biên dịch. FBX đổi lần nữa thì chạy do_clip.py (lệnh ở đầu tệp) và tao_su_kien.py trước.
2. Nghe từng WAV, rồi đi P01 đến P18 cả hai chiều, chém ở P14, ghi clip có tiếng.
3. Nếu đổi WAV: tao_am.py, kiem_am.py, tao_su_kien.py, rồi b7.
