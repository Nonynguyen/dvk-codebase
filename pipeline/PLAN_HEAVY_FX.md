# Plan: SFX và VFX cho chém mạnh (`AS_SlashHeavy`), bản chém chay

25-12-2026. Trạng thái: **đã có bản mock chém chay, chờ chủ dự án xem.** Chỉ bật khi có cờ `-DVKHeavyFX`.

**Mock khác plan:** hình vẽ bằng C++ (`DVKHeavyFX.cpp`, ProceduralMesh), chưa dùng Niagara. Tiếng ở `audio/fx_heavy/tao_fx.py` (cần scipy), nhập bằng `b8_heavy_fx.py`, vào `/Game/DVK/V2/FX`; chưa đi qua `DVKAudioTable.inl`. Hướng vệt trắng lấy từ đường mũi kiếm thật, giây 1,283 tới 1,353 (bản đầu đặt cứng chéo ngang là sai, đã sửa). Giật camera và rung tay cầm do FX gọi, chưa sửa `luc`.

**Nhịp bản 2 (25-12):** đỉnh đòn dời từ 1,30 sang **1,353**, lúc kiếm đã xuống hết; số 1,30 trong phần plan bên dưới là bản cũ. Bảng `Beat` trong `DVKHeavyFX.cpp`: lơ lửng 0,68 s, bổ 0,067 s, khựng 0,10 s, cả đòn 2,58 s (gốc 2,27). `dvk.HeavyFX.Timing 0` trả nhịp gốc để so.

**Quay lại:** `quay_fx.sh <tên> <góc> [test|mốc] [fps]`. Tiếng chỉ đúng nhịp ở 30 fps; ở 60 fps bản ghi âm dài gấp đôi. Clip hiện có lấy hình 60 fps, tiếng của lượt 30 fps (`thu2`, bản 2: `sau2`).

**Chưa làm:** đo GPU, 20 đòn liên tiếp, ngắt đòn giữa chừng, hạ âm nền, P06, bản đóng gói (`/Game/DVK/V2/FX` nạp bằng đường dẫn, phải thêm vào danh sách cook).

**Gỡ:** bản trước mock ở `pipeline/ue_final/cpp/sao_luu/truoc_heavy_fx/`.
Mẫu: `Videos/Screen Recordings/Screen Recording 2026-12-25 021348.mp4` ("How to make an axe hit feel heavy").
Ảnh từng khung: `kit/reports/FX_HEAVY/tham_chieu/`.

## Video có gì, lấy gì

| Lớp trong video | Thấy trong khung hình | Bản chém chay |
|---|---|---|
| Hit reaction + hit stop | Đối thủ gập người, nhịp khựng | Bỏ reaction. Giữ khựng rất ngắn ở đỉnh đòn |
| Red flash + screen shake | Đối thủ thành bóng đỏ hồng khoảng 5-7 khung; hình rung, nhòe | Bỏ flash. Giữ rung |
| Blood | Máu đỏ sẫm từ thân đối thủ, đọng trên đất | Bỏ |
| Slash and sparks | Vệt trắng thẳng, dài hơn khung hình, sáng khoảng 6-8 khung (0,2-0,27 s), tắt thì để lại nét đen mảnh | Làm, là điểm nhấn chính |
| (không ghi chữ) | Vũ khí rực đỏ cam trước và sau cú chém | Làm |
| (không ghi chữ) | Vòng cung đen mảnh theo đường vung | Làm |
| (không ghi chữ) | Tàn lửa cam bay lơ lửng, còn lại sau đòn | Làm |

Số khung chỉ gần đúng: video là bản quay lại màn hình, có nhiều khung lặp.
**Video không có tiếng** (đo -91 dB, trên màn hình đang tắt loa), nên phần SFX dưới đây là đề xuất, không phải chép theo mẫu.

## Trạng thái hiện tại của đòn

- Clip 2,367 s: rời đất 0,65; cao nhất 0,93; chạm đất 1,25; lưỡi nhanh nhất 1,30 (39,1 m/s); cửa sổ chém 1,23-1,33.
- `luc` trong `cau_hinh.json` chỉ khai cho `AS_Combo2`. Chém mạnh có `Power = 0`, tức **hiện không giật camera, không rung tay cầm**.
- Chưa có hiệu ứng hạt nào, chưa có module Niagara trong `Build.cs`.
- Tiếng đang có: nhảy, váy, chạm đất, vút mạnh, giáp.
- Mũi kiếm thấp nhất vẫn cách đất 10,9 cm. Vì vậy **không làm tia lửa kiếm cày đất**; bụi chỉ bốc từ chân lúc tiếp đất.

## Dòng thời gian (giây trong clip)

| Lúc | Hình | Tiếng |
|---|---|---|
| 0,65-1,20 | Lưỡi rực dần từ gốc tới mũi, tàn lửa rơi lác đác | Gầm trầm dâng dần, tắt gọn ngay trước 1,20 |
| 1,13 | | Vút mạnh (đã có, giữ nguyên) |
| 1,20-1,36 | Vòng cung đen viền đỏ theo lưỡi | |
| 1,25 | Bụi thấp tỏa từ hai chân | Chạm đất (đã có) thêm lớp trầm |
| **1,30** | Vệt trắng lóe, rung camera, 40-60 tia lửa bắn theo hướng chém, khựng | Tiếng xé: nổ gọn, trầm rơi, kim loại ngân |
| 1,30 + 0,2 | Vệt trắng tắt, còn nét đen mảnh thêm khoảng 0,1 s | Âm nền hạ 4 dB rồi về trong 0,5 s |
| tới khoảng 2,3 | Lưỡi nguội dần, 20-30 tàn lửa bay lên rồi tắt | Lách tách nhỏ dần |

Màu: lõi trắng ngà, rìa đỏ cam, nét tối gần đen. Không dùng vàng tươi, xanh hay tím.

## Các bước

### 1. Bộ khung `DVKHeavyFX.h/.cpp`
- Một lớp, cùng kiểu `FDVKAudio`: đọc vị trí montage mỗi khung, kích theo bảng mốc trên. Chỉ chạy khi `Drive == &Setup->SlashHeavy`.
- Đòn kết thúc hoặc bị ngắt (`FinishSlash`): tắt rực, dừng sinh hạt, trả play rate về cũ. Hạt đã bay thì để tự tắt.
- Mọi con số (màu, cỡ, thời gian, lực) để thành biến `dvk.HeavyFX.*`, chỉnh được ngay khi chơi. `dvk.HeavyFX 0` tắt tất cả để so trước và sau.

### 2. Cảm giác nặng
- Khựng: hạ `Montage_SetPlayRate` còn 10% trong 0,05 s thật. Chém chay mà khựng lâu sẽ giống giật hình.
- **Bẫy:** tốc độ capsule tính theo vị trí clip nhân `Drive->PlayRate`, nên lúc khựng nhân vật vẫn trượt. Phải nhân thêm hệ số khựng.
- Không dùng time dilation toàn cục: phím T quay chậm đang dùng nó.
- Rung camera: biên độ nhỏ, tắt trong 0,3 s, cộng `Kick` sẵn có bằng cách thêm `"AS_SlashHeavy": 1.0` vào `luc`. Không đụng `ArmGoal`, mục camera quỳ đang dừng theo lệnh.

### 3. Vệt chém và vòng cung
- **Vệt trắng:** một tấm phẳng quay về camera, trục dọc theo hướng mũi kiếm đi từ khung 37 tới 40. Dài thử 4,5 m, dày 6 cm, vật liệu phát sáng hai lớp (lõi trắng, nét đen).
- **Vòng cung:** dải lưới dựng bằng C++ từ gốc và mũi lưỡi. Ở 60 FPS mũi kiếm đi khoảng 65 cm mỗi khung, nối thẳng sẽ gãy khúc, nên nội suy cong 8 đoạn mỗi khung.
- **Lưỡi rực:** dùng overlay material trên `Sword`. Không sửa vật liệu lưỡi kiếm đã chốt.

### 4. Hạt: tia lửa, tàn lửa, bụi chân
- Niagara có sẵn trong UE 5.9 trên máy, có mẫu `DirectionalBurst` để dựng từ đó. Thêm plugin và module `Niagara`.
- **Rủi ro chính:** chưa thử tạo và chỉnh hệ Niagara hoàn toàn bằng script Python trong dự án này. Thử việc này trước tiên. Không được thì làm tia và tàn lửa bằng instanced mesh trong C++, hình đơn giản hơn nhưng chắc chắn chạy.
- Tối đa khoảng 150 hạt sống cùng lúc, không va chạm.

### 5. Âm thanh
Thêm vào `audio/_nguon/tao_am.py`, sinh bằng mã nên không vướng bản quyền:

| Nhóm mới | Số bản | Cách dựng |
|---|---|---|
| `fx_gam` | 1 | 45-90 Hz dâng dần 0,5 s, cắt gọn |
| `fx_xe` | 3 | Nổ nhiễu 30 ms, trầm rơi 120 xuống 40 Hz, tấm kim loại ngân 0,4 s |
| `fx_dap` | 2 | Thân trầm và sỏi, phát chồng lên `cham_dat` |
| `fx_tan` | 2 | Lách tách thưa dần 0,9 s |

- Tên không bắt đầu bằng `kiem_` và không vào `IsWhoosh`, vì bài thử đòi mỗi đòn đúng một tiếng vút.
- Mốc thêm qua `tao_su_kien.py`, chép ra `DVKAudioTable.inl`; không sửa tay tệp sinh tự động.
- Đỉnh từng tệp -3 dBTP. Kiểm thêm mức tổng tại 1,25-1,35 vì bốn tiếng chồng nhau.

### 6. Kiểm
1. Sao lưu C++, Config, `.uproject`, `cau_hinh.json`. Khóa UE qua `khoa.sh`.
2. Biên dịch, thử trên `LV_TestAnim`, rồi trên đảo ở P06 (rừng tối) và P14 (đồng cỏ sáng). Vệt trắng dễ chìm ở nơi sáng.
3. Quay cùng đòn tắt và bật FX, ghép cạnh khung mẫu. Quay có tiếng thì không dùng `-benchmark`, vì cờ này tắt âm.
4. **Đạt khi:**
   - vệt trắng lóe lệch đỉnh đòn không quá 1 khung;
   - chân không trượt lúc khựng;
   - vẫn đúng một tiếng vút mỗi đòn;
   - 20 đòn liên tiếp không sót hạt hay lưỡi còn rực;
   - FX thêm không quá 0,5 ms GPU ở 1080p;
   - các đòn chuột trái không đổi.
5. Bạn chơi thử bằng `Thu_Animation.bat`: xem hình và nghe tiếng. Tiếng phải duyệt bằng tai.

Thứ tự làm: thử Niagara -> bước 1, 2 -> 3 -> 5 -> 4 -> 6. Sau bước 3 đã có bản xem được.

## Ngoài phạm vi

- Mục tiêu, sát thương, hit reaction, bóng đỏ, máu: để đợt sau. Khi đó gắn vào cùng mốc 1,30.
- Váy hở khi quỳ và camera cắt chân khi quỳ: đang dừng theo lệnh. Cả hai lộ ở chính đòn này nên sẽ còn thấy trong clip quay.
- Đóng gói bản mới.
