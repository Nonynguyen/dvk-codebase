# Giai đoạn 2: hoàn thiện nhân vật (từ 2026-12-23 18:00)
Chủ dự án yêu cầu: làm đúng concept, tóc dùng texture "hair new", gắn lại xương và animation chuẩn hơn, chạy song song. **Không chạy UE dưới bất kỳ dạng nào** (kể cả commandlet).

## Luật chung
- Ngoại hình: pipeline/KNIGHT_ART_SPEC.md. Trục, đơn vị, cách xuất FBX: pipeline/MOCK_CONTRACT.md.
- E:\Model\... chỉ đọc. Không đụng cửa sổ Blender PID 2720, Painter PID 2500 và 27128, UnrealEditor 27568. Chỉ dừng tiến trình do mình tạo.
- Blender headless: "/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --disable-autoexec [file] --python-exit-code 1 -P script.py -- args. Mỗi lệnh dưới khoảng một phút, dài thì chạy nền.
- File tạm chỉ trong thư mục con riêng của track: `Luu_tu_nhap/<track>/`
- Không ghi đè file của track khác. Cần file của track khác thì đọc bản sao. Không sửa kit/state/status.json, tracks.json.
- Ảnh kiểm chứng (kể cả dở dang) lưu vào kit/reports/<mã>/01/, chúng tự hiện lên bảng theo dõi của chủ dự án. Đặt cạnh ảnh concept cùng góc khi so. Tự xem ảnh trước khi báo xong. Không nói đạt nếu thiếu bằng chứng.
- Báo cáo cuối ngắn, tiếng Việt: file, số đo, đã kiểm gì, còn lỗi gì.

## Nền chung đã khóa
- Lưới nguồn: models/nhan-vat/blender/Knight_v003.blend (LOW). Thứ tự đỉnh, UV và hình khối KHÔNG đổi. UV khớp 100% với lưới đã bake (trừ body_low1, eyes: xem A12-da).
- Bộ xương: tên, cha con và tư thế nghỉ của 74 xương trong SK_NuHiepSi.fbx v3 đã khóa. Track rig chỉ được THÊM xương.
- Kiếm: 156 cm, gốc ở điểm nắm, mũi +127,4 cm, đuôi -28,6 cm, gắn Sword_R transform 0.

## Bộ texture cuối (tên slot = tên bộ)
| Bộ | Mesh | Map bake sẵn (E:\Model\Ghostblade fix new\02_GEO\Bake\Map) | Người làm |
|---|---|---|---|
| ArmorUpper | mọi mesh armor_upper1, và giap_xich (UV của nó nằm ở vùng trống của bộ này) | Armor\Armor upper | chính |
| ArmorLower | blinn29 | Armor\Armor downper | chính |
| Cloth | blinn34 | Clothes | chính |
| PK | blinn31 | PK | chính |
| Head, Body, Eye | head, body1, eyes1 | Body | track da |
| Hair | tóc | bộ HairTexture_* | track tóc |
| Sword | SM_KiemVong | bake mới | track kiếm |

Đầu ra texture: models/nhan-vat/textures/Knight/T_<Bộ>_BC.png (sRGB), _N.png (DirectX), _ORM.png (R=AO, G=Roughness, B=Metallic, tuyến tính). 2048 hoặc 4096 theo bộ.

## Phân chia
| Track | Mã báo cáo | Sở hữu |
|---|---|---|
| Tóc | A13 | models/nhan-vat/script/a13_*.py, Knight_Hair.blend, models/nhan-vat/fbx/Hair/, models/nhan-vat/textures/Hair/ |
| Rig và trọng số | A09 | models/nhan-vat/script/a08_*.py, a09_*.py, Knight_Rig.blend, models/nhan-vat/fbx/ |
| Chuyển động | A10 | anims/kiem/script/a10_*.py, Knight_Anim.blend, anims/mocap/, anims/kiem/fbx/goc/ |
| Kiếm | A07 | models/kiem/script/a07_*.py, Sword.blend, models/kiem/fbx/Sword/, models/kiem/textures/Sword/ |
| Da, mặt, mắt | A12 | models/nhan-vat/script/a12_skin*.py, models/nhan-vat/nguon/Skin/, models/nhan-vat/textures/Skin/ |
| Giáp, vải, bạc (Painter) | A11 | tiến trình chính |
