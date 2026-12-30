---
name: harness
description: Quy trình khung cho agent làm một dự án game 3D từ concept tới bản đóng gói - thứ tự giai đoạn, vòng lặp mỗi việc, cổng kiểm, mẫu giao việc, luật dừng.
---
# Harness: cách chạy một dự án

## Luật cứng

1. **Tệp gốc của người dùng chỉ đọc.** Làm trên bản sao trong dự án.
2. **Không đóng, không ghi đè ứng dụng người dùng đang mở.** Tắt tiến trình theo PID do mình mở, không theo tên.
3. **Tài nguyên độc quyền phải qua khóa** (Unreal, Painter, biên dịch). Một tệp một chủ.
4. **Sao lưu trước khi đè.** Dùng git cho mã, cấu hình, script từ ngày đầu; dự án mẫu không làm và phải giữ nhiều thư mục sao lưu tay.
5. **Không có bằng chứng thì không ghi đạt.** Chưa thử thì viết "chưa thử".
6. **Người dùng bảo dừng là dừng hẳn**, gồm cả việc đang xếp hàng. Không tự chạy lại.
7. **Không gửi gì ra ngoài** khi chưa được bảo. Không ghi thông tin riêng vào báo cáo.

## Thứ tự giai đoạn

Mỗi giai đoạn xong khi qua cổng. Các mục trong một giai đoạn làm song song được.

| # | Giai đoạn | Đầu ra | Cổng | Tệp |
|---|---|---|---|---|
| 0 | Hiểu đề | Danh sách yêu cầu có số, bộ ảnh concept đủ, tệp gốc đã kiểm kê | Mỗi yêu cầu có cách kiểm | kiem-chung |
| 1 | Hợp đồng | Tên, trục, đơn vị, pivot, định dạng JSON, ai sở hữu tệp nào | Một khối 1 m qua trọn dây chuyền vẫn đo đúng 100 cm | dieu-phoi, luoi-uv-bake |
| 2 | Khối thô chơi được | Đi hết tuyến, camera, một đòn đánh | Kẹt 0, rơi 0 | moi-truong, ue-nhap, ue-gameplay |
| 3 | Nhân vật | Lưới, bake, màu, xương, trọng số | Ảnh cạnh concept; chiều cao Blender và UE trùng nhau | luoi-uv-bake, son-mau, mau-va-vat-lieu, rig |
| 4 | Chuyển động | Clip, chuỗi đòn, né, vải, tóc | Trượt chân đi thẳng dưới 1 cm mỗi bước (mức dự án mẫu đạt) | ghep-animation, anim-tu-video-mau, toc |
| 5 | Cảnh thật | Thay từng món cùng tên | Đi lại tuyến, vẫn kẹt 0 | moi-truong, dao-cu |
| 6 | Ánh sáng, âm thanh | Theo concept | Không cháy trắng, không đen kịt; ghi âm trong game | ue-anh-sang, am-thanh |
| 6b | Hiệu ứng đòn đánh | Mockup được chọn, rồi mới vào game | Tham số do người dùng chốt; lửa khớp lưỡi dưới vài px; tắt cờ thì game không đổi | [vfx/](../vfx/README.md) |
| 7 | Tốc độ | Đạt mục tiêu ở điểm nặng nhất | p95 khi GPU rảnh, có mốc trước và sau | ue-anh-sang |
| 8 | Đóng gói | Bản Shipping | Giải nén chỗ khác rồi chạy; thử một máy khác | ue-dong-goi |

Bài học về thứ tự:

- **Đóng gói thử ngay sau giai đoạn 2**, đừng đợi cuối. Dự án mẫu cook lần đầu rất muộn; lỗi hình mờ do DPI chỉ lộ ra khi người dùng chơi bản gói.
- **Chốt lưới và UV trước khi sơn; chốt xương trước khi làm clip; chốt clip thân trước khi tính vải.** Đổi ngược thứ tự là làm lại phần sau.
- **Đo tốc độ sớm ở đoạn đi, không chỉ ở điểm đứng.** Chỗ nặng nhất nằm giữa hai mốc đo.
- **Việc theo gu thì mockup trước.** Lửa đi qua bảy bản trang trước khi chốt; sửa một trang nhanh hơn nhiều so với biên dịch, nạp và quay lại.
- **Động tác từ video thì duyệt theo bốn nấc:** xương đọc từ clip, bản phác bấm phím được, nhân vật thật, rồi mới vải. Dự án giáo thay hẳn combo hai lần; cả hai lần tốn nhất là phần đã dựng lên nhân vật từ clip một góc máy.
- **Clip chốt rồi mới chụp nền cho mockup hiệu ứng.** Đổi clip là phải chụp lại cả ba lượt.

## Vòng lặp cho mỗi việc

```
1. ĐỌC      yêu cầu gốc, concept, tệp knowledge-base của mảng (đọc kỹ "Đã thử và bỏ")
2. NGƯỠNG   viết phép thử và con số trước khi làm
3. MỐC GỐC  chụp và đo hiện trạng, cùng góc, cùng điều kiện
4. SAO LƯU  rồi sửa MỘT thứ, bằng script chạy lại được
5. ĐO LẠI   cùng cách; mở ảnh ra xem thật
6. NGHI     số lạ thì kiểm phép đo trước; số đẹp thì cấy một lỗi giả xem có bắt được không
7. GHI      đạt, không đạt hoặc chưa thử, kèm đường dẫn bằng chứng
            ghi rõ đạt ở đâu: Blender, mockup, editor hay bản gói
8. HỌC      điều mới mất công tìm ra thì thêm vào knowledge-base
```

### Đổi một thứ thì phải đổi theo

| Đổi | Kéo theo |
|---|---|
| Clip một đòn | Vải của nó và đòn kế, `anim_info.json`, nạp lại, mốc tiếng, nền mockup |
| Dáng thân của một đòn | So lại cả dáng với clip mẫu ở mọi góc, ẩn váy; vải; hai bộ ảnh (có và không váy) |
| Chiều dài vũ khí | Clip, camera, hộp va chạm; UV giữ được nếu chỉ giãn đoạn trơn |
| Quãng tiến | Điểm đặt chân, bảng tốc độ capsule |
| Nhịp montage | Tốc độ capsule, giờ phát tiếng |
| C++ | DLL editor, rồi mới cook |
| Tài nguyên nạp bằng chuỗi | Danh sách `DirectoriesToAlwaysCook` |

Lặp tối đa ba lần cho cùng một cách. Vẫn hỏng thì đổi hướng, hoặc ghi rõ hạn chế rồi làm việc khác.

## Mẫu giao việc cho agent con

```
Mục tiêu: <một câu, kết quả nhìn thấy được>
Đọc trước: knowledge-base/<tệp>.md, <hợp đồng>, <3 tới 6 tệp>
Yêu cầu gốc: <trích đúng số trong đề bài>
Đã biết: <điều đã thử và loại>
Bạn sở hữu: <glob tệp>. Không đụng tệp khác.
Tài nguyên: <được mở UE/Blender không, mấy tiến trình, tên khóa>
Đầu ra: <đường dẫn, tên>; READY.txt ghi sau cùng
Cổng kiểm: <phép thử và ngưỡng>
Báo cáo: đạt / không đạt / chưa thử, đường dẫn bằng chứng, điều chưa chắc
```

Trước khi gửi, đối chiếu lại với đề bài. Dự án mẫu từng bảo thêm vũ khí mà không xem giới hạn 40 đến 70 món, kết quả là 131.

Dùng agent con khi việc độc lập và phải đọc nhiều. Việc vài lệnh thì tự làm. Người kiểm phải khác người làm.

## Kết thúc phiên

1. Không còn tiến trình, khóa hay hàng đợi nào của mình.
2. Mã và dữ liệu cần để dựng lại không nằm riêng trong `tmp/`. Dự án rìu từng để cả quy trình animation ở đó. Chép ra `script/` và `du-lieu/` rồi **diễn tập dựng lại ở thư mục trống**, so với bản thật.
3. Tệp trạng thái của dự án nói đúng: xong gì, dở gì, việc kế, chỗ sao lưu.
4. Quyết định của người dùng đã ghi lại, để phiên sau không hỏi lại hoặc làm ngược.
5. Báo người dùng ngắn gọn: thứ dùng được ngay ở đâu, chỗ nào chưa thử, lỗi nào còn.
