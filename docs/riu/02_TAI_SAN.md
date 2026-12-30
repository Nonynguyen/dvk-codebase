# Tài sản

## Bản dùng
| Tệp | Là gì |
|---|---|
| `models/riu/blender/Riu.blend` | Rìu có màu. `SM_RiuVong` đang hiện; `RIU_quad` ẩn trong collection `RIU_QUAD` |
| `models/riu/blender/Riu_Low.blend` | Rìu trước khi gắn texture |
| `models/riu/painter/Riu.spp` | Project Painter, 25 lớp, 24 lớp có mask |
| `models/riu/fbx/SM_RiuVong.fbx`, `_LOD1`, `_LOD2` | 8.218, 3.210, 1.044 tam giác; một vật liệu tên `Riu` |
| `models/riu/textures/T_Riu_BC.png`, `T_Riu_N.png`, `T_Riu_ORM.png` | 4096 × 4096; normal DirectX |
| `anims/riu/blender/Combo_v6.blend` | Đòn vung, thân đã duyệt, vải cứng |
| `anims/riu/blender/Combo_v7.blend` | Như v6, vải đã mô phỏng, chờ duyệt |

FBX đã nhập lại ngày 25-12-2026 để đo: cả ba LOD dài từ −127,1 tới 75,5 cm (202,6 cm).

**`SM_RiuVong` hay `RIU_quad`?** Cùng hình, cùng 4.326 đỉnh. `SM_RiuVong` đã chia tam giác trước khi bake: dùng cho Painter và game. `RIU_quad` (92,3% tứ giác) để sửa dáng và chụp wireframe.

## Trục và gốc
- Rìu: gốc ở giữa chỗ quấn tay, +Z về phía mũi giáo, lưỡi hướng −X, mặt trước −Y. Viên đá ở z ≈ 0,27 m, chuôi ở z ≈ −1,27 m.
- Nhân vật: nhìn về −Y, tay phải ở −X, cao 1,95 m.
- Cảnh `Combo_v*.blend`: `Armature` (142 xương, action `ArmatureAction`, khung 0–150, ba vòng), `SK_NuHiepSi`, `hair_mesh_LOD1`, `SM_RiuVong` (action riêng `SM_RiuVongAction`, **không gắn vào xương**).

## Bản lưu
| Chỗ | Chứa |
|---|---|
| `anims/riu/du-lieu/` | Mã và dữ liệu của `anims/riu/tmp/vong`, `anims/riu/tmp/xuong`, `anims/riu/tmp/xuong_b` kèm khung hình của `axe.mp4`, và script của `anims/riu/tmp/slash2` |
| `models/riu/script/Kiem/` | Script kiểm cây rìu, chép từ `anims/riu/tmp/` |
| `models/riu/painter/Riu_truoc_khi_tat.spp` | Bản Painter lúc 4:17, trước lần lưu 11:27 |
| `anims/riu/video/cu_combo_3don/`, `web_combo_cu\` | Combo 3 đòn đã bỏ |

## Thư mục `anims/riu/tmp/` (6,3 GB)
| Thư mục | Cỡ | Xóa được không |
|---|---|---|
| `anims/riu/tmp/vong` | 1,1 GB | **Không**, đang là chỗ làm việc |
| `anims/riu/tmp/xuong`, `anims/riu/tmp/xuong_b` | khoảng 0,5 GB | **Không**; script đọc từ đây |
| `anims/riu/tmp/Riu_High.blend`, `bake_*.npz`, `orn_*.npz` | khoảng 2 GB | Dựng lại được, nhưng phải bake lại |
| `anims/riu/tmp/cu` | 1,1 GB | Bản Painter và bake cũ. Hỏi chủ dự án |
| `anims/riu/tmp/slash`, `anims/riu/tmp/slash2` | 1,75 GB | Combo đã bỏ. **Đã hỏi, chủ dự án chưa trả lời** |
| `anims/riu/tmp/aura` | 0,4 GB | Khung render của sét, dựng lại được |

## Phụ thuộc bên ngoài
- Rig: `models/nhan-vat/blender/Knight_Rig.blend`. Dự án kiếm có thể sửa tệp này; khi đó đòn dựng lại sẽ khác. `Combo_v*.blend` đã chứa sẵn bản rig lúc dựng.
- Painter: `pipeline/sp91.py`, `sp91_layers.py`; SubstancePainterMCP (biến `DVK_SP_MCP`).
- Video mẫu: `axe.mp4` trong thư mục Videos của người dùng. Không rõ bản quyền; chỉ dùng tham khảo chuyển động, không phát hành kèm video so sánh.
- Ảnh concept: `models/riu/ref/concept_riu.jpg`. Không rõ tác giả; ghi nguồn khi đưa vào portfolio.
