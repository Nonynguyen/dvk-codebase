# VFX vũ khí

Mọi thứ về hiệu ứng, tách khỏi phần còn lại của dự án để dùng lại cho vũ khí và nguyên tố khác.

| Thư mục | Chứa |
|---|---|
| [chung/](chung/docs/README.md) | Nét chém, nhịp đòn, đường lưỡi, mockup. Không thuộc nguyên tố nào |
| [fire/](fire/docs/README.md) | Lửa |
| [weather/](weather/docs/README.md) | Mưa, mặt ướt, sương, chớp. Đã vào game: phím R, D-pad trái |
| [lightning/](lightning/knowledge-base/set-lan-tren-vu-khi.md) | Sét trên rìu. Mới có bản xem thử Blender, chưa có code game |
| *(nguyên tố sau: `ice/`, `lightning/`...)* | Cùng khuôn: `docs/` và `knowledge-base/` |

Trong mỗi thư mục, `docs/` là **dự án này đang có gì** (tệp, số đã chốt, cách chạy); `knowledge-base/` là **bài học dùng lại được** ở dự án khác.

## Cần làm gì thì đọc

| Việc | Tệp |
|---|---|
| Thêm hiệu ứng cho rìu, giáo | [THEM_VU_KHI](chung/docs/THEM_VU_KHI.md) |
| Thêm băng, sét, độc | [THEM_NGUYEN_TO](chung/docs/THEM_NGUYEN_TO.md) |
| Xem số đã chốt của kiếm | [VU_KHI_KIEM](chung/docs/VU_KHI_KIEM.md), [LUA_TREN_KIEM](fire/docs/LUA_TREN_KIEM.md) |
| Chỉnh lửa | [fire/docs](fire/docs/README.md) |
| Làm mockup, đọc video mẫu, nhịp đòn | [net-chem-va-mockup](chung/knowledge-base/net-chem-va-mockup.md) |
| Lửa trông giả, viết shader | [lua-tren-vu-khi](fire/knowledge-base/lua-tren-vu-khi.md) |
| Sét lan từ viên đá ra lưỡi | [set-lan-tren-vu-khi](lightning/knowledge-base/set-lan-tren-vu-khi.md) |
| Tiếng lửa | [tieng-lua](fire/knowledge-base/tieng-lua.md) |
| Mưa, mặt ướt, vũng nước, sét trời | [mua-va-mat-uot](weather/knowledge-base/mua-va-mat-uot.md) |

## Code chia ba tầng

```
DVKFXCore     đường lưỡi, giao diện nguyên tố        không biết vũ khí, không biết lửa
DVKFire       lửa                                     không biết nhân vật, không biết kiếm
DaoVongKiem   hồ sơ vũ khí + nối vào nhân vật         chọn vũ khí nào, nguyên tố nào, số nào
```

Bản trước khi tách: `pipeline/ue_final/sao_luu_truoc_tach_code/`.
