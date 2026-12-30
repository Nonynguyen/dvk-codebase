# Giáo Đảo Vọng Kiếm: tài liệu bàn giao

Cập nhật 25-12-2026. Dành cho lập trình viên hoặc phiên Claude tiếp nhận dự án.

**Dự án là gì:** cây giáo dựng từ một ảnh concept, cùng bộ với kiếm và rìu của Đảo Vọng Kiếm, kèm trọn bộ động tác cầm giáo cho nữ hiệp sĩ và một bản Unreal chơi được.

**Đang ở đâu:** giáo xong, có màu. Combo 4 đòn ở **bản 16**, đã vào Unreal, **chờ chủ dự án duyệt**. Đi, chạy, né, cắm giáo nghỉ cũng đã vào game nhưng còn dùng vải kiểu cũ.

## Đọc gì trước
| Tệp | Nội dung |
|---|---|
| [03_TRANG_THAI.md](03_TRANG_THAI.md) | Xong gì, lỗi còn lại, việc kế tiếp, quyết định của chủ dự án |
| [01_QUY_TRINH.md](01_QUY_TRINH.md) | Lệnh chạy lại từng bước |
| [02_TAI_SAN.md](02_TAI_SAN.md) | Tệp nào ở đâu, bản nào đang dùng, thư mục nào xóa được |
| [04_LOI_DA_GAP.md](04_LOI_DA_GAP.md) | Bẫy riêng của dự án, lịch sử 16 bản và vì sao làm lại |

Cách làm dùng lại được cho dự án khác nằm ở kho chung `knowledge-base/README.md`. Các tệp liên quan nhất:
- `anim-tu-video-mau.md`, **phần 2**: dựng combo từ clip nhiều góc máy.
- `vai-mo-phong-tren-xuong.md`: váy và khăn.
- `dao-cu-tu-concept.md`, mục E: dựng vũ khí. `son-mau-painter-tu-dong.md`: tô màu trong Painter.
- `ue-gameplay-cpp.md`, `ue-nhap-va-dung-map.md`: đưa bộ vũ khí vào game.

## Xem nhanh
| Muốn xem | Mở |
|---|---|
| **Chơi thử trong Unreal** | `Choi_Giao.bat` |
| Tiến trình và combo bấm thử (U, K) | `anims/giao/web/index.html` |
| Đi và chạy, né, nghỉ | `anims/giao/web/di_chay.html`, `ne.html`, `nghi.html` |
| Các bước làm cây giáo | `models/giao/web/index.html` |
| Combo trong Blender | `anims/giao/blender/Danh_giao_thu17.blend`, action `Chuoi` |

Phím trong game: chuột trái đánh thường (3 đòn), chuột phải đòn 4, WASD và Shift đi chạy, Q né, F cắm giáo.

## Luật an toàn
1. Bộ giáo dùng chung rig, da và script Painter với kiếm: sửa `models/nhan-vat` hay `pipeline/sp91*.py` thì kiểm lại cả kiếm.
2. Giáo và kiếm chung một dự án Unreal. Tài nguyên của giáo ở `/Game/DVK/Giao`; không nhập gì của giáo vào `/Game/DVK/V2`.
3. Không đóng Blender, Painter, Unreal không do mình mở. **Không động vào cửa sổ Painter của rìu**: giáo dùng cổng 60055, rìu 60041.
4. Đừng xóa `models/giao/script/uv_khoa.json`: mất nó là phải bake và tô lại từ đầu.
5. Đừng chạy `giao_05_mau.py` (đè texture xuất từ Painter), và đừng chạy riêng `giao_06_export.py` từ `Giao_Mau.blend` (giáo quay về 247 cm).
6. Mỗi bản động tác một tệp `.blend` mới. Không đè, không xóa bản cũ.
