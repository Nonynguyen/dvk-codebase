# Kiếm một tay: nhịp và mốc đòn

Mã: hàm `Kiem()` trong `game/DaoVongKiem/Source/DaoVongKiem/DVKWeaponFX_Kiem.cpp`. Chủ dự án chốt ngày 25-12-2026. **Đừng đổi khi làm vũ khí khác.** Lửa của kiếm: [LUA_TREN_KIEM](../../fire/docs/LUA_TREN_KIEM.md).

Khung 30/giây trong clip.

| Đòn | Vệt | Vung | Đỉnh | Hết | Lực | Khựng, giây | Nhát | Nhịp |
|---|---|---|---|---|---|---|---|---|
| `AS_Light1` | 6,4 | 6,4 | 8,0 | 10,2 | 0,45 | 0,035 | 0 | chém |
| `AS_Light2` | 8,6 | 8,8 | 10,7 | 13,0 | 0,50 | 0,035 | 1 | chém |
| `AS_Light3` | 12,8 | 12,6 | 14,6 | 16,8 | 0,68 | 0,050 | 2 | chém |
| `AS_Light4` | 12,4 | 12,8 | 14,4 | 15,6 | 1,08 | 0,150 | 3 | đâm |
| `AS_SlashMove` | 11,2 | 12,0 | 14,0 | 16,5 | 0,45 | 0 | 0 | chém |

Lưỡi: từ 0,16 tới 1,0 chiều cao lưới. Xương: `Sword_R`.

## Mức lực đòn 4

| Mức |Hệ số clip `DVK_LUC` | Quãng tiến đo trong game | Nén / khựng / rung gợi ý |
|---|---|---|---|
| Cũ | bản trước | 51,7 cm | 1,00 / 0,08 s / 0 |
| Vừa | `vua` | 66,2 cm | 1,00 / 0,12 s / 0 |
| **Mạnh (đang dùng trong game)** | `manh` | 73,7 cm | 1,20 / 0,15 s / 0,5 |
| Rất mạnh | `rat_manh` | 81,2 cm | 1,40 / 0,18 s / 1,0 |

"Rung thêm" là rung và phóng nhẹ ảnh 2D của trang. Trong game là `dvk.Lua.Rung`, cùng công thức với trang.

## Chém mạnh

`AS_SlashHeavy` còn là bản thử, chỉ có khi mở với `-DVKHeavyFX`, vẫn dùng lửa đời đầu. Số nằm trong `DVKHeavyFX_Manh.cpp`, không nằm trong hồ sơ vũ khí.
