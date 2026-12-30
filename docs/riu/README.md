# Rìu Đảo Vọng Kiếm: tài liệu bàn giao

Cập nhật 25-12-2026. Dành cho lập trình viên hoặc phiên Claude tiếp nhận dự án.

**Dự án là gì:** cây rìu hai tay dựng từ một ảnh concept, cùng bộ với kiếm của game Đảo Vọng Kiếm, kèm hiệu ứng sét và một đòn vung lặp cho nữ hiệp sĩ. Dùng cho portfolio, sau đó có thể vào game.

**Đang ở đâu:** cây rìu xong. Đòn vung bản 6 đã được chủ dự án duyệt; bản 7 (thêm vải bay) **chờ duyệt**. **Chưa có gì trong Unreal.**

## Đọc gì trước
| Tệp | Nội dung |
|---|---|
| [03_TRANG_THAI.md](03_TRANG_THAI.md) | Xong gì, lỗi còn lại, việc kế tiếp, điều đang chờ chủ dự án |
| [01_QUY_TRINH.md](01_QUY_TRINH.md) | Lệnh chạy lại từng bước |
| [02_TAI_SAN.md](02_TAI_SAN.md) | Tệp nào ở đâu, tệp nào là bản dùng, tệp nào chỉ là bản lưu |
| [04_LOI_DA_GAP.md](04_LOI_DA_GAP.md) | Bẫy riêng của dự án này |

Cách làm và bài học dùng lại được nằm ở kho chung `knowledge-base/README.md`. Các tệp liên quan nhất:
- `anim-tu-video-mau.md`: dựng đòn từ video.
- `dao-cu-tu-concept.md`: dựng vũ khí từ ảnh.
- `son-mau-painter-tu-dong.md`: điều khiển Painter bằng script.
- `vfx/lightning/knowledge-base/set-lan-tren-vu-khi.md`: sét.

## Xem nhanh
| Muốn xem | Mở |
|---|---|
| Cây rìu | `models/riu/blender/Riu.blend` |
| Các bước làm rìu | `models/riu/web/index.html` |
| Đòn vung bản 7 | `anims/riu/video/Don_vung_riu_set_v7.mp4` |
| So với video mẫu | `anims/riu/video/Don_vung_so_voi_mau_v7.mp4` |
| Tiến trình animation | `anims/riu/web/index.html` |

## Luật an toàn
1. **Không xóa `anims/riu/tmp/`** khi chưa đọc [02_TAI_SAN.md](02_TAI_SAN.md). Script vẫn đọc và ghi ở đó.
2. Rìu dùng chung rig, da và script Painter với kiếm: sửa `models/nhan-vat` hay `pipeline/sp91*.py` thì kiểm lại cả kiếm.
3. **Không đóng Blender, Painter, Unreal không do mình mở.** Dự án giáo và kiếm hay chạy cùng lúc.
4. Chạy `anims/riu/tmp/vong/kt.sh` hoặc `vai.sh` sẽ **ghi đè `anims/riu/tmp/vong/Combo.blend`**. Bản an toàn là `anims/riu/blender/Combo_v6.blend` và `Combo_v7.blend`; đừng ghi vào hai tệp này.
5. Đừng đóng gói lại UV: xóa `models/riu/script/uv_khoa.json` là phải bake và sơn lại từ đầu.
