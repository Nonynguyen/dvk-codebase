# Knowledge-base: làm game 3D bằng agent, từ concept tới bản đóng gói

Chưng cất từ dự án "Đảo Vọng Kiếm" và hai dự án vũ khí đi kèm, rìu và giáo (UE 5.9, Blender 5.2, Substance Painter 9.1.1; tháng 12-2026). Viết cho **agent ở phiên khác hoặc dự án khác**, chưa biết gì về dự án này.

- **Bắt đầu một dự án hoặc một mảng việc:** đọc [HARNESS.md](HARNESS.md), rồi tệp của mảng đó.
- **Làm tiếp dự án kiếm:** đọc `../docs/README.md` trước. Rìu: `docs/riu/README.md`. Giáo: `docs/giao/README.md`.

Mỗi tệp có cùng khung: tóm tắt, quy trình, mã dùng lại, **đã thử và bỏ**, bẫy, cổng kiểm bằng số, điều chưa giải quyết, nguồn.

## Chọn tệp theo việc

| Đang cần | Đọc |
|---|---|
| Chia việc cho nhiều agent, khóa tài nguyên, dừng cho sạch | [dieu-phoi-nhieu-agent.md](dieu-phoi-nhieu-agent.md) |
| Quyết đã đạt hay chưa; nghi ngờ một con số | [kiem-chung-va-bang-chung.md](kiem-chung-va-bang-chung.md) |
| Giảm lưới, UV, bake normal và AO | [luoi-uv-bake.md](luoi-uv-bake.md) |
| Điều khiển Substance Painter bằng script | [son-mau-painter-tu-dong.md](son-mau-painter-tu-dong.md) |
| Sơn màu theo concept: giáp, vải, da, mắt | [mau-va-vat-lieu-nhan-vat.md](mau-va-vat-lieu-nhan-vat.md) |
| Dựng xương, trọng số, xuất FBX | [rig-va-trong-so.md](rig-va-trong-so.md) |
| Ghép clip, chuỗi đòn, lướt né, duỗi tay, chống trượt chân, váy | [ghep-animation.md](ghep-animation.md) |
| Chỉ có video mẫu: đọc xương, dựng đòn, vũ khí hai tay; combo nhiều đòn từ clip nhiều góc máy (phần 2) | [anim-tu-video-mau.md](anim-tu-video-mau.md) |
| Váy, khăn bay theo đòn, bớt ăn vào tay chân | [vai-mo-phong-tren-xuong.md](vai-mo-phong-tren-xuong.md) |
| Đưa thêm một bộ vũ khí vào game đã có | [ue-gameplay-cpp.md](ue-gameplay-cpp.md), [ue-nhap-va-dung-map.md](ue-nhap-va-dung-map.md), mục có chữ "giáo" |
| Hiệu ứng chém, lửa, kiếm nung, mockup cho người dùng chọn | Thư mục riêng: [vfx/README](../vfx/README.md) |
| Mưa, mặt ướt, sương, sét phủ lên map có sẵn | [mua-va-mat-uot](../vfx/weather/knowledge-base/mua-va-mat-uot.md) |
| Tóc hair card, bím tết | [toc-hair-card.md](toc-hair-card.md) |
| Vũ khí, phụ kiện từ ảnh concept | [dao-cu-tu-concept.md](dao-cu-tu-concept.md) |
| Đảo, rừng, phế thành, rải vật | [moi-truong-theo-script.md](moi-truong-theo-script.md) |
| Nhập tài nguyên và dựng map UE bằng Python | [ue-nhap-va-dung-map.md](ue-nhap-va-dung-map.md) |
| Nhân vật, camera, tay cầm bằng C++ | [ue-gameplay-cpp.md](ue-gameplay-cpp.md) |
| Ánh sáng, FPS, hình mờ, tự chỉnh theo máy | [ue-anh-sang-va-hieu-nang.md](ue-anh-sang-va-hieu-nang.md) |
| Đóng gói, gửi máy khác | [ue-dong-goi.md](ue-dong-goi.md) |
| Âm thanh tự tổng hợp; đổi bản thu thành vòng lặp | [am-thanh-tong-hop.md](am-thanh-tong-hop.md) |
| Thêm làng, nhà vào được, động vật, mini map vào map đã có | Mục "Bài học từ làng chợ cháy" trong [moi-truong-theo-script.md](moi-truong-theo-script.md), [ue-gameplay-cpp.md](ue-gameplay-cpp.md) |
| Dựng công trình lớn nhiều tầng, đổ nát, có nội thất và chiến trường | Mục "Bài học từ lâu đài đổ nát" trong [moi-truong-theo-script.md](moi-truong-theo-script.md), [son-mau-painter-tu-dong.md](son-mau-painter-tu-dong.md) |

## Tra theo dấu hiệu

| Thấy | Khả năng cao là | Tệp |
|---|---|---|
| Vũ khí lăn ngược giữa nhát chém | Nội suy quaternion giữa khóa thưa | anim-tu-video-mau |
| Tay giật dù đường đi mượt | Khuỷu chọn từng khung, chiều nắm đổi giữa đòn | anim-tu-video-mau |
| Dáng chân bành, hông thấp hơn gối | Chỉnh tay cộng dồn; so lại với clip, ẩn váy | anim-tu-video-mau |
| Người cứng dù tay chân đúng | Vai, đầu đứng im; các đốt lưng quay cùng lúc | anim-tu-video-mau |
| Tay sai mãi không sửa được | Ngực đang xoay ngược | anim-tu-video-mau |
| Bàn chân vặn so với gối | Hướng bàn chân lấy thẳng từ video | anim-tu-video-mau |
| Vải nhăn cụm, giật, không bay | Mỗi dải một kiểu; thiếu độ trễ từ gốc ra ngọn | vai-mo-phong-tren-xuong |
| Hai Painter tranh nhau cổng | Cờ remote luôn mở 60041 | son-mau-painter-tu-dong |
| Sửa script mà lần chạy sau mất | Đang sửa tệp sinh ra; sửa tệp sinh ra nó | anim-tu-video-mau |
| UV hết khớp bake sau khi sửa lưới | Đóng gói lại UV; phải khóa bố cục | dao-cu-tu-concept |
| Chân trượt khi đi, chạy | Khai sai tốc độ clip; đo lại từ chân trụ | ghep-animation |
| Số đo clip sai hết ngay từ khung 0 | FBX chỉ có clip không mang tư thế nghỉ | rig-va-trong-so |
| Vai, khuỷu xoắn hoặc xẹp | Thiếu xương xoắn, xương nửa góc | rig-va-trong-so |
| AO đen cả mesh, normal vẫn đẹp | Lưới high quay mặt vào trong | luoi-uv-bake |
| Bake nhiều món, chỉ món cuối đúng | `use_clear` đang bật | dao-cu-tu-concept |
| Da đỏ gắt ở mép bóng | SSS quá mạnh | mau-va-vat-lieu-nhan-vat |
| Kim loại trông nâu | Phản chiếu mặt đất; đo trước khi sửa | mau-va-vat-lieu-nhan-vat |
| Sửa AO mà UE không đổi | `r.AllowStaticLighting` đang bật | mau-va-vat-lieu-nhan-vat |
| Painter không có lệnh tạo layer | Đúng, API 9.1.1 không có; xem cách vượt | son-mau-painter-tu-dong |
| Tóc biến mất ở vài tư thế | Khung bao của tóc theo Leader Pose | toc-hair-card |
| Vật hở hoặc chìm mặt đất | Đặt theo heightfield thay vì ray cast | moi-truong-theo-script |
| Texture báo cỡ 32, nhân vật trắng đen | Texture đang biên dịch ngầm | ue-nhap-va-dung-map |
| Script UE thiếu subsystem | Đang chạy commandlet | ue-nhap-va-dung-map |
| Rừng tụt FPS | Gió làm bóng vẽ lại mỗi khung | ue-anh-sang-va-hieu-nang |
| Game mờ, ảnh chụp lại nét | Windows phóng tỉ lệ DPI | ue-anh-sang-va-hieu-nang |
| Bản gói thiếu nhân vật, editor đủ | Nạp bằng chuỗi, cook không thấy | ue-dong-goi |
| Quay phim trong game không có tiếng | `-benchmark` tắt âm | am-thanh-tong-hop |
| Lửa hoặc vệt chém lệch kiếm lúc vung nhanh | Ảnh trễ một khung so với log | vfx/chung |
| Lửa trông giả | Vẽ bằng nhiễu; dùng flipbook và bộ đệm nhiệt | vfx/fire |
| Cú chém đầu không có hiệu ứng | Chưa nạp trước vật liệu, khung bao rỗng | vfx/chung |
| Mưa như dính vào màn hình | Giọt bắn đặt theo điểm ảnh, hoặc không chạm đất dưới tán cây | vfx/weather |
| Vành trong suốt quanh nhân vật khi mặt đất ướt | Đo độ phẳng trúng người; phản chiếu dò theo màn hình | vfx/weather |
| Đã sửa mà người dùng vẫn thấy lỗi cũ | Họ mở bản đóng gói cũ; xem đường dẫn tiến trình | vfx/weather |
| Tay đâm vẫn cong dù đã kéo dài | Mới vươn 88–91%; đích IK là chuôi kiếm | ghep-animation |
| Clip mới mà quãng tiến cũ, chân trượt | Quên chép mục trong `anim_info.json` | ghep-animation |
| Chân trượt lúc khựng đòn | Chỉ giảm tốc montage, chưa giảm capsule | ue-gameplay-cpp |
| Biên dịch không ghi được DLL | Cửa sổ game đang mở | dieu-phoi-nhieu-agent |
| Phim 60 hình/giây lệch tiếng | Ghi âm tất định chỉ đúng ở 30 | am-thanh-tong-hop |
| Cả map chậm đi sau khi thêm nội dung | Mốc đo đã cũ; đo lại map cũ trên bản mã hiện tại | ue-anh-sang-va-hieu-nang |
| Bài thử bản đóng gói báo 0 lỗi quá nhanh | Không đọc được CSV, quãng đường bằng 0 | ue-dong-goi |
| Texture không ai sửa vẫn hiện trong git | Chữ ký nhập tính theo ngày giờ tệp | ue-nhap-va-dung-map |
| Kẹt ở bậc cuối cầu thang | Lỗ sàn hẹp hơn đầu nhân vật | moi-truong-theo-script |
| Đồ vẽ bằng Painter trông bẩn gấp đôi | Vật liệu gốc còn bật cháy, muội, rêu | son-mau-painter-tu-dong |
| Ảnh chụp không có HUD | `HighResShot`; đổi sang `Shot showui` | ue-gameplay-cpp |
| Đã bảo dừng mà map vẫn bị ghi | Còn chỗ xếp hàng khóa | dieu-phoi-nhieu-agent |
| Game văng ngay sau khi mở map, `nvlddmkm` 153 | Lumen async treo card NVIDIA; tắt `r.Lumen.DiffuseIndirect.AsyncCompute` | ue-dong-goi |
| Đóng gói đứng im, log trống | C++ mới hơn DLL editor | ue-dong-goi |
| Đòn đánh trong bài thử chậm hơn bản cũ | Máy thử chụp ảnh giữa đòn | kiem-chung-va-bang-chung |
| Đổi nhân vật xong phím không ăn | Bảng phím cũ chưa gỡ, hoặc phím đang giữ bị bỏ qua | ue-gameplay-cpp |
| Tay chìm vào ghế khi nhìn từ bên | Chỉnh góc bằng mắt; cho máy tìm góc | rig-va-trong-so |
| Màu loang lổ sau khi nhập lưới | UV mới đi với ảnh cũ | son-mau-painter-tu-dong |

## Độ tin cậy

- Mã mẫu chép từ script đã chạy trong dự án; đã đối chiếu tự động với tệp nguồn. Ngoại lệ là vài dòng công thức rút gọn, lệnh có chỗ điền `<...>` và mẫu lời giao việc. Chúng **không được chạy lại** khi viết bộ này.
- **(chưa kiểm)**: chưa có bằng chứng. **(suy ra)**: suy từ số đo hoặc mã. **(kiến thức chung)**: không đến từ dự án.
- Số FPS chỉ đúng với RTX 3080. Phần mềm đổi phiên bản thì kiểm lại, nhất là API Painter và UE.
- Mã mẫu dùng `DVK` (gốc repo), `DVK_UE`, `DVK_BLENDER`; khai ở `moi_truong.sh`.
- Script đầy đủ nằm trong `../models/*/script`, `../anims/*/script`, `../pipeline`, `../audio/_nguon`. Sang dự án khác thì chép cả script được nhắc ở mục Nguồn.

## Thêm bài học mới

1. Ghi vào tệp của mảng đó; chỉ mở tệp mới khi không mảng nào hợp. Mảng mới thì thêm vào hai bảng trên.
2. Ghi điều kiện, con số, nguồn. Hướng hỏng cũng đáng ghi như hướng thành công.
3. Kết luận cũ sai thì sửa ngay tại chỗ, chuyển cái sai vào "Đã thử và bỏ".
4. Không ghi tên người, tài khoản, token.
