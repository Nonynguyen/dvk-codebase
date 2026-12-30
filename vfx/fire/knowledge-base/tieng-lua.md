---
name: tieng-lua
description: Dùng khi làm tiếng cho vũ khí lửa hoặc vũ khí có phép - tiếng bật, tiếng vù theo nhát chém, tránh chói và tránh tiếng "keng"; từ khóa - whoosh, CC0, dark fantasy, đỉnh tiếng trùng nhát chém, phổ hẹp.
---
# Tiếng lửa cho vũ khí

Nền tảng chung (vòng lặp, LUFS, ghi âm trong game): [am-thanh-tong-hop](../../../knowledge-base/am-thanh-tong-hop.md). Mã: `audio/fx_lua/tao_lua2.py`.

## Hai loại tiếng, hai cách làm

| | Tiếng bật | Tiếng chém |
|---|---|---|
| Phải nghe như | lửa củi bén lên, có chất phép, trầm | "vù" theo từng nhát |
| Không được | "vù", chuông, "keng" | gắt, chói |
| Cách dựng | dập trầm mềm, lửa củi, lửa qua cộng hưởng dưới 320 Hz, hợp xướng mờ, vang đá | lửa CC0 san phẳng phổ, dải 150 tới 650 Hz dâng rồi hạ theo tốc độ vũ khí, cắt trên 2,6 kHz |
| Khớp hình | dài đúng bằng số giây đường cháy (`RunLength`) | đỉnh ở giây `WhooshPeak` trong tệp; code gọi sớm đúng chừng đó |
| Khi bị ngắt | tắt dần 0,15 giây | tắt dần 0,06 giây |

## Đã bị chê, đừng lặp lại

- **Tự tổng hợp toàn bộ, thêm dải 2,5 tới 8 kHz cho "gắt":** nghe chói.
- **Tiếng bật kiểu "vù":** không đúng, phải là tiếng đốt.
- **Tiếng đốt củi trơn:** chưa đủ chất fantasy.
- **Lớp thép, lớp lấp lánh, sin tắt dần trên 400 Hz:** thành tiếng "keng". `do_keng.py` tìm đỉnh phổ hẹp kéo dài: bản bị chê 19 tới 27 dB, bản đạt dưới 7 dB.

## Cách chốt với người dùng

Làm trang nghe thử có nhiều phương án đặt tên chữ cái, cho nghe đúng trong chuỗi đòn, chốt từng loại riêng. Mẫu: `kit/reports/FX_HEAVY/nghe_tieng_lua/index.html`.

## Quy tắc nguồn

Chỉ dùng mẫu CC0, ghi trang gốc vào `NGUON.txt`. Lấy game khác làm tham khảo về cảm giác thì được, không lấy tiếng của họ.

## Chưa giải quyết

Tiếng của rìu (nặng, chậm) và giáo (nhanh, mảnh) **chưa làm**. Gợi ý chưa thử: rìu hạ dải trung tâm xuống, giáo rút ngắn phần dâng.
