# Nguồn tiếng của làng

Toàn bộ 34 tệp WAV trong thư mục này do `tao_am_lang.py` tự tổng hợp bằng numpy và scipy, dùng lại bộ hàm của `audio/_nguon/tao_am.py`. Không dùng bản thu, không tải âm nào về, không cần ghi công. Chạy lại sẽ ra đúng tệp cũ vì mọi số ngẫu nhiên có hạt giống cố định.

- `python audio/lang/tao_am_lang.py` tạo WAV; thêm chữ có trong tên để chỉ tạo vài tệp.
- `python audio/lang/tao_am_lang.py kiem` đo, ghi `am_lang.json` (cùng cấu trúc `audio/audio.json`) và ảnh dạng sóng ở `kit/reports/LANG/L10/`.

48 kHz, 16 bit. Tiếng một lần: mono. Nền cầu tàu và gió: stereo, lặp. Biển hiệu bản lặp: mono, để đặt đúng chỗ.
