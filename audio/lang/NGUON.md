# Nguồn tiếng của làng

`AMB_Lang_CauTau_Loop` là bản thu thật: "Sea and river wave sounds", sóng sông Vistula, CC0, https://opengameart.org/content/sea-and-river-wave-sounds, lấy đoạn từ giây 97 của bản 5 phút (`nguon/Vistula_97s.wav`).

33 tệp WAV còn lại do `tao_am_lang.py` tự tổng hợp bằng numpy và scipy, dùng lại bộ hàm của `audio/_nguon/tao_am.py`. Các tệp này không dùng bản thu, không tải âm nào về, không cần ghi công. Chạy lại sẽ ra đúng tệp cũ vì mọi số ngẫu nhiên có hạt giống cố định.

- `python audio/lang/tao_am_lang.py` tạo WAV; thêm chữ có trong tên để chỉ tạo vài tệp.
- `python audio/lang/tao_am_lang.py kiem` đo, ghi `am_lang.json` (cùng cấu trúc `audio/audio.json`) và ảnh dạng sóng ở `kit/reports/LANG/L10/`.

48 kHz, 16 bit. Tiếng một lần: mono. Nền cầu tàu và gió: stereo, lặp. Biển hiệu bản lặp: mono, để đặt đúng chỗ.
