# Thời tiết: mưa và mặt ướt

Chủ dự án duyệt cả sáu kiểu ngày 31-12-2026. **Đã vào game**: bấm **R** hoặc **D-pad trái** để đổi lần lượt Hiện tại, Mưa phùn, Mưa dầm, Bão, Sương mù, Tạnh mưa. Tên kiểu đang chọn hiện trên bảng phím.

## Trong game

| Tệp | Việc |
|---|---|
| `Source/DaoVongKiem/DVKWeather.h/.cpp` | `UDVKWeather` (World Subsystem): bảng sáu kiểu `Kinds`, tốc độ chuyển `Pace`, sét mỗi `StrikeEvery` = 10 giây, đèn, sương, vòm trời, gió cỏ, tiếng |
| `Source/DVKWeather/DVKWeatherView` | Hai lượt vẽ: làm ướt GBuffer ngay sau base pass; mưa, nước bắn, tia chớp sau Tonemap |
| `Shaders/DVKWeather.usf` | Công thức, chuyển từ `mockup/thoi_tiet.js` |
| `audio/_nguon/tao_am_thoi_tiet.py`, `audio/thoi_tiet/` | Tiếng mưa, gió bão, ba tiếng sấm, tự tổng hợp |
| `pipeline/ue_final/b13_thoi_tiet.py` | Nhập năm tiếng vào `/Game/DVK/V2/Audio` |

- **Không sửa map, không sửa vật liệu.** Lúc vào game là "Hiện tại": không đọc, không ghi, không thêm lượt vẽ. Giá trị gốc được chụp lại trước lần đổi đầu tiên và trả về khi quay lại "Hiện tại".
- **Chỗ có mái thì khô**: một SceneCapture nhìn từ trên xuống, chỉ chụp lại khi người chơi đi xa 25 m. Trong nhà (tia thẳng lên chạm mái, trừ cây) thì bớt sương và tiếng mưa nhỏ, đục đi.
- **Khác mockup, theo góp ý khi chơi thử 31-12-2026:** nước bắn đặt theo vị trí trên mặt đất, không theo điểm ảnh, nên không bám lên người; dưới tán cây vẫn có (mặt đất tìm bằng độ sâu); giọt nước có mức sáng tối thiểu để thấy được trong rừng tối; bỏ hạt mưa sát ống kính; vũng nhỏ hơn, lúc mưa thì mờ, tạnh mới soi rõ; cỏ và đất ướt chỉ bóng vừa.
- **Viền quanh nhân vật:** có hai nguồn. Phép tìm chỗ phẳng phải bỏ điểm nằm trên vật đứng trước (`Ok` trong `WetPS`); và `r.Lumen.Reflections.ScreenTraces` được tắt trong lúc có thời tiết, trả lại khi về "Hiện tại". Lỗi loại này chỉ lộ khi chạy và xoay camera: `bash vfx/weather/script/thu_phim.sh thu_dong <thư mục>`.
- Sửa số của một kiểu: sửa `Kinds` trong `DVKWeather.cpp`, và `KIEU` trong mockup cho khớp.
- Lệnh thử (bản Development): `dvk.ThoiTiet bao 1` đổi ngay; `dvk.Set` đánh một tia; `dvk.Set 1` giữ chớp để chụp. Tham số chạy: `-DVKThoiTiet=bao`.
- Chụp, đo trong game: `bash vfx/weather/script/thu_game.sh <tên> thanh,rung goc,bao do`. Thử phím: `bash vfx/weather/script/thu_phim.sh`.

Đo 31-12-2026, 1920x1080, RTX 3080, bản editor `-game`, mỗi khung:

| Chỗ (ms khung / ms GPU) | Hiện tại | Mưa dầm | Bão | Sương mù |
|---|---|---|---|---|
| Rừng già | 12,6 / 12,1 | 12,1 / 11,6 | 12,2 / 11,7 | 12,5 / 12,0 |
| Cổng thành | 10,7 / 10,1 | 10,5 / 10,0 | 10,7 / 10,1 | 10,9 / 10,4 |
| Trong quán rượu | 9,9 / 9,4 | 9,9 / 9,4 | 10,0 / 9,4 | 10,2 / 9,8 |

Đo trước khi tăng số giọt bắn và đổi cách tìm mặt đất; chưa đo lại. Số giữa (p50). Bão không tốn hơn vì nắng tắt thì bớt được bóng đổ.

## Mockup

Mở: `Xem_Thoi_Tiet.bat`, hoặc `python vfx/weather/script/tien_do.py chay` rồi vào http://127.0.0.1:4047/

| Tệp | Việc |
|---|---|
| `mockup/thoi_tiet.js` | Shader, sáu kiểu thời tiết (`KIEU`), tốc độ ướt và khô (`TOC`), tiếng tổng hợp |
| `mockup/index.html` | Trang điều khiển và bảng theo dõi |
| `mockup/du_lieu/` | Lớp ảnh đã đóng gói cho ba góc |
| `script/chup.sh`, `chup_lop.py` | Chụp lại cảnh: một lượt Unreal qua `khoa.sh`, khoảng 2,5 phút, không ghi vào map. Ảnh thô ở `Luu_tu_nhap/thoi_tiet` |
| `script/dong_goi.py` | Ảnh thô thành `du_lieu` |
| `script/tien_do.py` | Cập nhật bảng theo dõi, cùng lệnh với `pipeline/lang/tien_do.py` |
| `script/chup_trang.mjs` | Chụp và đo trang bằng Chrome chạy ngầm |

## Giới hạn

- Trong game: tiếng chưa ai nghe kiểm; chưa thử trên máy yếu.
- Trong game: vật ở xa hơn 70 m tính như không có mái che, và vũng nước chỉ có trong 60 m.
- Các dòng dưới đây nói về mockup.
- Máy quay đứng yên, nhân vật không cử động. Phản chiếu chỉ thấy vật có trong khung hình.
- Góc rừng lúc âm u được nâng sáng và màu ánh trời chọn bằng mắt (`dong_goi.py`), vì ảnh chụp lúc dừng hình chưa kịp mở phơi sáng.
- Làng đang xây nên vài nhà xa ở góc bìa rừng là hình lúc chụp.
- Chỉ mượn hướng hình ảnh của The Witcher 3 và ELDEN RING, không dùng tài nguyên của hai game.
