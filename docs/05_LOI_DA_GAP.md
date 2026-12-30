# Bẫy đã gặp

## Hình ảnh

| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Hình mờ khi chơi, ảnh chụp lại nét | Windows phóng 125%: game chạy 2048x1152 rồi bị kéo giãn | `bAllowHighDPIInGameMode=True`. Đã sửa |
| Mảng ca rô xám dưới đất | Ảnh chụp khi bật `ShowFlag.Collision 1` | Không phải lỗi vật liệu. Chụp lại không bật cờ |
| Rừng đen kịt sau khi chặn cháy trắng | Chặn phơi sáng quá tay | Chỉnh `vung_dong` trong `anh_sang.json`, luôn xem cả bìa rừng P12, P13, P15 |
| Lưỡi kiếm trông nâu | Kim loại phản chiếu mặt đất | Giữ nguyên vật liệu |
| Vải mất màu đã chỉnh | Xuất lại Cloth từ `Knight.spp` | Dùng bản trong `models/nhan-vat/textures/Knight`, chỉnh qua các script ở `pipeline/a12/` |

## Tốc độ

- **Rừng chậm là do vẽ lại bóng cây.** Gió làm bóng bị tính lại mỗi khung. Bóng cứng cho cây và `ResolutionLodBiasDirectional=-0.5` là hai thay đổi hiệu quả nhất. Chỉnh cỏ, Lumen hay sương gần như không giúp gì. Bảng thử đủ: `kit/reports/U1/01/report.md`.
- **Chỗ nặng nhất là P07 đến P08**, không phải P06.
- **Giá trị trong `DefaultEngine.ini` thắng mức đồ họa.** Đặt cvar ở đó rồi đổi Low hay Epic đều không ảnh hưởng tới nó. Một lượt đo gốc từng hỏng vì ini đã sửa trước khi đo.
- **`r.DynamicRes.OperationMode` mặc định là 0.** Chỉ gọi `SetDynamicResolutionEnabled(true)` thì chưa bật gì; phải đặt cvar này thành 1.
- Quên `-DVKNoAuto` khi đo thì độ nét tự đổi, số đo vô nghĩa.
- Đo khi có game hoặc editor khác đang mở cũng cho số sai. Lần mở đầu 57 giây từng đo được là do hai bản cùng nạp.

## Unreal

| Hiện tượng | Cách xử lý |
|---|---|
| `/Game/...` thành `C:/Program Files/Git/Game/...` | `export MSYS_NO_PATHCONV=1` |
| Vật đặt tay trong map biến mất | `b5_canh` dựng lại từ đầu; đặt qua `placements_*.json` |
| Lệnh chờ hàng vẫn chạy sau khi đã bảo dừng | Dừng agent chưa đủ. Xem `khoa.sh xem`, tắt cả tiến trình đang chờ khóa |
| Khóa kẹt | Kiểm không còn UE chạy, rồi xóa tệp trong `pipeline/ue_final/khoa/` |
| Đóng gói báo `CHUA DUOC COOK` | Tạo tệp `pipeline/dong_goi/DUOC_COOK` |
| Cook lấy mã cũ | Chạy `bien_dich.sh` trước; bước cook dùng DLL editor |
| Tay hoặc xích lệch vị trí sau khi nhập lại xương | Translation Retargeting của các xương ở [03_TAI_SAN.md](03_TAI_SAN.md) phải là Animation |

## Đòn đánh và hiệu ứng

| Hiện tượng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Clip mới vào game mà chân trượt, đi quãng cũ | Chép FBX nhưng quên mục trong `V3/anim_info.json` | Chép cả mục đó rồi chạy `b4_nhan_vat`; `nap_va_chup4.sh` chưa làm bước này |
| Tay đâm vẫn cong | Mới vươn 88 đến 91%; đích IK là chuôi kiếm | Xem `DUOI TAY %` trong log, cần từ 99,8 |
| Lửa lệch lưỡi khi vung nhanh | Ảnh `MovieFrame` N là khung game N−1 | Khung log `f` dùng ảnh `f+1` |
| Phim 60 hình/giây lệch tiếng | Ghi âm tất định chỉ khớp ở 30 | Quay hai lượt rồi ghép |
| Chân trượt lúc khựng | Chỉ giảm tốc montage | Nhân `HeavyFX->Rate` vào tốc độ capsule |
| Biên dịch không ghi được DLL | Cửa sổ game từ editor đang mở | Dùng `Luu_tu_nhap/dvk_tam`, hoặc chờ đóng |
| Trang mockup giật, máy cạn RAM | Nhiều trang mở cùng lúc | Chỉ mở một |
| Ảnh Chrome headless không đổi | Hết giờ, còn tệp cũ | Xóa tệp ra trước khi chụp |

**Đừng xóa đệ quy `Luu_tu_nhap/dvk_tam`:** `Content` bên trong là junction tới tài nguyên thật.

## Cảnh báo giả khi kiểm bản đóng gói

- `Canonical table chunk not found` là thông tin, không phải lỗi. `chay_thu.sh` từng báo KHONG DAT vì dòng này.
- Bản 0104 có 10 tài nguyên ToolsetRegistry lọt vào gói, vô hại; từ bản 0118 đã hết.
- Bản Development mở một cổng TCP: đó là UE Trace (`Control listening on port`). Shipping không mở.
- Game thoát với mã khác 0 khi chạy kèm `-ExitAfterCsvProfiling`: kiểm log có `Fatal` không, đừng chỉ nhìn mã thoát.

## Làm việc với nhiều agent

- Chỉ một người sửa và biên dịch C++. Người khác gửi đề xuất.
- Mỗi agent một thư mục báo cáo và một thư mục tạm riêng.
- Đọc đề bài trước khi yêu cầu thêm nội dung. Số gươm giáo vượt đề bài là do bỏ qua bước này.
- Script kiểm bị nới ngưỡng cho khớp kết quả thì không còn là bằng chứng. Ghi rõ khi nới.
- Đừng tin báo cáo "đã xong" nếu chưa mở tệp hoặc ảnh ra xem.
