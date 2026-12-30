# Lỗi đã gặp và lịch sử các bản

Bài học chung nằm ở kho `knowledge-base`. Đây chỉ là chuyện riêng của dự án giáo.

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Giáo tự nhiên ngắn lại | Chạy lại bước xuất từ `Giao_Mau.blend` | Luôn kết thúc bằng `giao_11_dai.py` |
| Texture mất phần sửa trong Painter | Chạy `giao_05_mau.py` | Xuất lại từ `Giao.spp` |
| Lệnh Painter chạy vào nhầm dự án | Cổng 60041 thường là cửa sổ rìu | Chỉ dùng cổng 60055, mở bằng `mo_painter_giao.ps1` |
| Bake hết RAM, VRAM | Phiên khác dùng chung GPU, hoặc bake song song | Một tiến trình |
| Sửa `m4_dung.py` làm hỏng combo, hoặc báo lỗi `assert` | `h7_dung.py` vá mã của nó bằng thay chuỗi | Đổi chuỗi bên này thì sửa cả bên kia |
| `st2.py`, `h4_trang.py`, `m3_trang.py`, `thu3.js` báo không thấy tệp | Dùng đường dẫn tương đối | Chạy đúng trong `anims/giao/tmp/slash` hoặc `anims/giao/tmp/moi` |
| Render mất khung cuối | Dải `a-b/bước` không tính `b` | Ghi `b + 1` |
| Không thấy nền vỡ trong ảnh | Chỉ hiện khi đường dẫn `.blend` có chữ `h7` | Render từ `anims/giao/tmp/h7` |
| Bật tắt váy trên trang thấy hai động tác khác nhau | Quên render lại bộ không váy | Render cả `r` và `r0` |
| Mũi giáo không chịu chạm đất | Hàm chặn sàn giữ cách nền 4,5 cm | `CAM` mở riêng cho cú giáng |
| Hông tụt xuống 21 cm khi nới chân | Bàn chân đặt xa quá tầm | Giữ `CHR` trong ±0,03 |
| Nâng hông thì chuôi giáo cắt chân trái | Tay cầm đứng yên theo hông cũ | Đổi `GIU` cùng lúc với `GH` |
| Sửa C++ mà game không đổi | Cửa sổ game giữ DLL | Đóng game rồi mới biên dịch |
| Đọc khớp clip `spear new` sai ở khung 247, 248, 250, 251 | Nhòe | Nội suy |

## Lịch sử combo
| Bản | Vì sao làm lại | Đã đổi |
|---|---|---|
| Bộ 1 (3 bản) | Giáo cầm ngược, tay bẻ ngược, hai chân ăn vào nhau; dựng từ `spear.mp4` một góc máy | Người dùng đổi clip mẫu |
| Bộ 2 (1 bản) | Có clip quay rõ ba góc | Thay hẳn |
| 1 | Bản đầu của combo 4 đòn | Khung 3D từ ba góc |
| 2 | Agent soi riêng cánh tay | Phạt khuỷu theo quãng đường thật |
| 3 | Tay giáp vặn ở đòn 2, xoay sai ở đòn 4 | Thân bị xoay ngược, sửa ở ngực |
| 4 | Đòn 4 chưa trùng sâu, chưa đập đất | Hông hạ, mũi cắm 15 cm, rơi nhanh |
| 5 | Lưng cứng | Đốt lưng lệch nhịp |
| 6 | Đòn 3 tay trái hời hợt | Hai tay duỗi thẳng, khua dứt khoát |
| 7 | Phải bổ bằng cạnh lưỡi, dáng thiếu lực | Điều khiển độ lăn quanh cán, thân hướng mũi giáo |
| 8 | Khuỷu trái chìa ra ngoài | Tay sau nắm ngửa, khuỷu khép |
| 9 | Tay trái lùi thêm về chuôi | Dời điểm nắm |
| 10 | Bàn tay trái cầm chưa chuẩn | Cẳng tay cắt ngang cán, ngón khép |
| 11 | Hạ trọng tâm đòn 4 | Hông hạ 9 cm |
| 12 | Bàn chân vặn vẹo | Bộ giải bàn chân mới. **Người dùng: "ổn rồi"** |
| 13 | Ghép trang phục | Mô phỏng vải lần đầu |
| 14 | Vải mềm hơn, bớt ăn tay chân | Va chạm theo lưới, giữ trong ngoài |
| 15 | Vải bay hơn | Dải lụa trễ dần |
| 16 | Chân đòn 4 bành; thiếu nhịp phụ | Trả chân về theo clip, thêm nhịp hông, ngực, đầu, vai. **Chờ duyệt** |

Các bản 4, 9, 11 mỗi lần hạ hông hoặc nới dáng một ít. Cộng lại thành dáng bành ở bản 15.
