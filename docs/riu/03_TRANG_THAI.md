# Trạng thái, 25-12-2026

## Xong
| Mục | Bằng chứng |
|---|---|
| Dáng theo concept | Viền trùng 96,9% (IoU), thừa 0,9%, thiếu 2,2% |
| Lưới và LOD | 8.218 / 3.210 / 1.044 tam giác, đo lại trên FBX |
| UV | 0 pixel chồng, 0 mặt lật, phủ 56,5% |
| Bake, normal DirectX | Đúng hướng (điểm khớp với lưới high 0,88; đọc kiểu OpenGL chỉ 0,50; số lúc làm) |
| Màu | 25 lớp trong Painter, xuất đủ BC, N, ORM |
| Sét lan từ viên đá | `anims/riu/video/Riu_aura_set_v3.mp4` |
| Đòn vung bản 6 | Chủ dự án duyệt |

## Chờ chủ dự án
1. **Duyệt bản 7**: vải bay vậy đã vừa chưa?
2. Tốc độ sét lan, và cánh bên phải có cho sét không.
3. Có xóa `anims/riu/tmp/slash` và `anims/riu/tmp/slash2` không.
4. Có đưa vào Unreal không. Đã đề xuất, chưa được xác nhận: **đừng tự làm**.

## Lỗi còn lại của bản 7
| Lỗi | Số đo | Mức |
|---|---|---|
| Vải cắt chân | 1.034 mặt cộng 17 khung, nặng nhất ở nhịp 39 (173) | Thấy được khi nhìn kỹ |
| Vải cắt thân | 32 mặt, hầu hết ở nhịp 45 | Nhẹ |
| Mép vải chìm sàn | tới 14,1 cm ở nhịp 21 | Sàn che trong video; sẽ lộ trên dốc |
| Cổ tay phải xoắn | tới 128° ở nhịp 35, trên 100° ở nhịp 32–36 | Da có thể thắt; mới phát hiện lúc viết tài liệu |
| Hai tay bắt chéo | nhịp 24, 25 | Nhẹ |
| Tay rời cán | trái khoảng 2 khung cuối cú quét, phải 1 khung ở nhịp 40 (theo nhật ký) | Nhẹ |

Tay và cán cắt vào thân hoặc đùi: **0/50 khung**.

## Chưa kiểm
- Mọi thứ trong Unreal: texture, LOD, vật liệu, va chạm.
- **Texture có khớp `Riu.spp` không.** Texture xuất 4:17; `Riu.spp` lưu lại 11:27 với thay đổi không rõ nguồn gốc. Trước khi vào game, xuất thử ra thư mục khác rồi so pixel.
- Texture rìu 4096, kiếm 2048. Chưa quyết có đồng bộ không.

## Việc kế tiếp, theo thứ tự (sau khi được duyệt)
1. So texture với `Riu.spp` như trên.
2. Chép chuyển động của rìu sang xương vũ khí, gồm khóa vị trí. Lý do ở `anim-tu-video-mau.md`, mục "Đưa vũ khí hai tay vào Unreal".
3. Cắt vòng chuẩn khung 50–100, xuất FBX. Thêm đoạn vào đòn và ra đòn: clip hiện chỉ là vòng lặp, không nối với Idle.
4. Nhập Unreal theo `knowledge-base\ue-nhap-va-dung-map.md`. Chỉ một phiên được dùng Unreal một lúc.
5. Khai rìu và nguyên tố sét theo `vfx\chung\docs\THEM_VU_KHI.md` và `THEM_NGUYEN_TO.md`.
6. Quyết định game đổi vũ khí thế nào: hiện chỉ cầm được một món.

## Quyết định của chủ dự án
- Dáng và màu theo concept, cùng bộ với kiếm.
- Sét mảnh, đi từ viên đá lan ra lưỡi.
- Đòn: quét **ngang ngực**, tay thẳng, tầm rộng, chân phải dạng mạnh, trọng tâm thấp, đầu nhìn trước, lưng mềm. Tay không vắt chéo, không vặn, không xuyên người.
- Duyệt phần đọc xương trước, xem video sớm, mở bằng Chrome.
- Combo 3 đòn đầu tiên đã bỏ, thay bằng một đòn theo `axe.mp4`.
