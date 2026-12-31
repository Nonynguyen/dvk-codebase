# L12: đo tốc độ, đóng gói

- 1080p, RTX 3080, 32 giây mỗi điểm (`do_sau.json`): P06 12,1 ms; tám điểm còn lại 10,5 đến 11,0 ms; P95 cao nhất 13,4 ms. Ngưỡng 16,7 ms.
- Đo map trước khi có làng trên cùng bản game: P06 12,2; P10 10,9; chợ 10,5 ms. Có làng: 12,2; 11,0; 10,8. Làng tốn 0 đến 0,3 ms.
- So với mốc đo đầu đêm (`../L01/do_moc.json`), mọi điểm chậm thêm 2 đến 3 ms, kể cả trên map cũ. Chưa rõ nguyên nhân: mã mới, vật liệu dựng lại hoặc trạng thái máy.
- Đi thử với đồ Painter: 1.287,5 m, kẹt 0, rơi 0. Bản đóng gói `dvk_lang_1231_deve` cho kết quả giống vậy.
- Muốn chạy `-DVKMode=lang` trong bản đóng gói, chép `kit/reference/thu_lang.csv` vào `Build/<mã bản>/kit/reference/`.
- Chưa có ảnh gần của khiên vỡ, biển hiệu và yên ngựa trong Unreal.
