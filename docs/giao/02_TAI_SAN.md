# Tài sản

## Bản dùng
| Tệp | Là gì |
|---|---|
| `anims/giao/blender/Danh_giao_thu17.blend` | **Combo bản 16**, có váy và khăn |
| `anims/giao/blender/DiChay_giao_thu2.blend` | Đi, chạy bản 2 |
| `anims/giao/blender/Ne_giao_thu2.blend` | Né bản 2 |
| `anims/giao/blender/Nghi_giao_thu1.blend` | Cắm giáo nghỉ bản 1 |
| `models/giao/blender/Giao_285.blend` | Giáo dài 285 cm, bản cầm trên tay |
| `models/giao/blender/Giao_Mau.blend` | Giáo gốc 247 cm; `GIAO_quad` (ẩn) là bản tứ giác để sửa |
| `models/giao/painter/Giao.spp` | Nguồn màu: 21 lớp, 20 mask |
| `models/giao/fbx/SM_GiaoVong.fbx`, `_LOD1`, `_LOD2` | 4.566 / 1.886 / 778 tam giác, một vật liệu `Giao` |
| `models/giao/textures/T_Giao_BC, _N, _ORM.png` | 4096; normal DirectX |
| `anims/giao/fbx/` | 14 clip 60 khung/giây và JSON quãng đi |
| `game/DaoVongKiem/` | Bản sao dự án game; phần của giáo ở `Content\DVK\Giao` |

FBX đo lại ngày 25-12-2026: từ −1,849 tới 1,002 m, dài 285,1 cm.

**Số tệp lệch số bản:** `Danh_giao_thu<N>` là combo bản `N − 1`. `thu1` là bộ đòn theo `spear new.mp4`, đã thay. `Combo_giao_thu1..3` là bộ đầu tiên, cũng đã thay.

## Trục và gốc
- Giáo: gốc ở giữa tay cầm quấn, +Z về mũi lớn, mặt trước −Y, bề rộng lưỡi theo X.
- Nhân vật: nhìn về −Y, 142 xương, có xương vũ khí `Sword_R`. Tay giáp là tay **phải**.
- Cảnh Blender: `Armature`, `SK_NuHiepSi`, `SM_GiaoVong` (action riêng `Giao_<tên>`, **không gắn vào xương**), `Toc_xem` (tóc chỉ để xem).

## Clip
| Trong Blender | Khung (60/giây) | Trong Unreal |
|---|---|---|
| `Danh1`, `Danh2`, `Danh3` | 52, 30, 46 | `AS_G_Danh1..3`, đã nối sẵn đoạn về thủ thế `Ve1..3` (28 khung mỗi đoạn) |
| `Danh4`, `Thu` | 82, 54 | `AS_G_Danh4`, có đoạn vào `Vao4` (16 khung) và thu giáo |
| `Chuoi` | 264 | Không vào game; cả chuỗi để sửa và xem |
| (tạo lúc xuất) | 240 | `AS_G_Idle`, thở nhẹ |
| `Di_lap`, `Chay_lap` | 64, 46 | `AS_G_Walk`, `AS_G_Run` |
| `Ne_toi`, `Ne_phai`, `Ne_lui`, `Ne_trai` | 80, 62, 126, 66 | `AS_G_Ne_F, _R, _B, _L` |
| `Nghi_vao`, `Nghi_lap`, `Nghi_ra` | 122, 240, 182 | `AS_G_Nghi_*` |
| `Nghi_vuon` | 106 | **Chưa vào game** |

## Script trong `anims/giao/script`
| Tiền tố | Việc | Còn dùng |
|---|---|---|
| `h1`–`h9` | Combo 4 đòn hiện tại | Có |
| `m4_dung.py` | Bộ giải tay và giáo. `h7_dung.py` đọc và vá mã của nó lúc chạy: **sửa ở đây là đổi combo** | Có |
| `m3_trang.py`, `mau_moi.html`, `mau_slash.html` | Trang index | Có |
| `t1_vai.py` | Váy, khăn, xích | Có |
| `d*`, `l*` / `n*` / `r*` | Đi chạy / né / nghỉ. `n2_dung.py` dùng lại phần đầu của `l2_dung.py` | Có |
| `ve.py` | Hàm vẽ xương chung | Có |
| `x*`, `g*`, `combo.js` | Combo đầu tiên | Bản lưu |
| `m1`, `m2`, `m4_bang`, `m5`, `m6` | Bộ đòn `spear new` | Bản lưu |

## Bản lưu
| Chỗ | Chứa |
|---|---|
| `anims/giao/du-lieu/` | Mã và dữ liệu nhỏ của `anims/giao/tmp/`, kèm khung hình clip combo |
| `anims/giao/tmp/h7/luu/` | Bảng dáng và script của từng bản combo |
| `models/giao/fbx/cu_247/` | FBX lúc giáo còn 247 cm |
| `anims/giao/tmp/kb_sao_luu/` | Kho kiến thức chung trước lần bổ sung 25-12-2026 |

## Thư mục `anims/giao/tmp/` (khoảng 16 GB)
| Thư mục | Cỡ | Xóa được không |
|---|---|---|
| `anims/giao/tmp/h7` | 9,6 GB | Đang là chỗ làm việc. Các `.blend` tên hai chữ cái (`qa`, `pb`...) là bản thử vải, bỏ được |
| `anims/giao/tmp/slash`, `anims/giao/tmp/moi` | 0,8 và 0,7 GB | **Không**; script và trang đọc từ đây |
| Tệp ở gốc `anims/giao/tmp/` (bake, high) | 1,4 GB | Dựng lại được, nhưng phải bake lại |
| `anims/giao/tmp/dichay`, `luot`, `nghi` | 1,7 GB | Chỉ sau khi đi, chạy, né, nghỉ đã chốt |
| `anims/giao/tmp/thu`, `ghep`, `soi*`, `chrk*`, `vid` | khoảng 1,9 GB | Của combo cũ và bài thử |

Chưa hỏi chủ dự án về việc xóa. Hỏi trước khi dọn.

## Phụ thuộc bên ngoài
- Rig: `models/nhan-vat/blender/Knight_Rig.blend`; texture nhân vật ở `models/nhan-vat/textures`. Dự án kiếm sửa rig thì combo dựng lại sẽ khác.
- Painter: `pipeline/sp91.py`, `sp91_layers.py`; SubstancePainterMCP (biến `DVK_SP_MCP`).
- Video mẫu trong thư mục Videos của người dùng: `spear slash new.mp4` (combo), `spear-walking-and-running.mp4`, `spear-dash.mp4`, `spear-relaxing.mp4`; `spear.mp4` và `spear new.mp4` của hai combo cũ. Không rõ bản quyền: chỉ tham khảo chuyển động, không phát hành kèm video so sánh.
- Ảnh concept: `models/giao/ref/concept.jpg`. Không rõ tác giả.
