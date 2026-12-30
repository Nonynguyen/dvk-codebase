# A10 / 02 / 2026-12-23

- Trạng thái: PASS. Người điều phối soát và chốt; agent nhân vật đo và chụp.
- Đầu vào: `models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx` (bản đã khóa tam giác), 17 clip trong `V3/Anim`, UE 5.9, map `LV_TestAnim` và `LV_DaoVongKiem_V2`.
- Khác phiếu: dùng lớp C++ `ADVKKnight` và `UDVKAnimInstance` thay Blueprint. Chuyển động được chuyển sang khung xương của nhân vật trong Blender trước khi xuất, nên UE không cần cấu hình retarget.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Chiều cao | lệch không quá 1% | Blender 197,11 cm, UE 197,11 cm | Đạt | `../../A08/02/report.md` |
| Gốc xương | 1 | 1 (`root`), 142 xương | Đạt | `cay_xuong_ue.png`, `ue_cay_xuong.json` |
| Scale | không bất thường | mọi xương scale 1 | Đạt | `../../A08/02/report.md` |
| Số kiếm khi chạy | 1 | 1, gắn socket `Sword_R` | Đạt | `tong_anh_ue.png`, `ue_phim/v3tg_clip.mp4` |
| Trượt chân khi đi thẳng 180 cm/s | nhỏ | 29 bước: trung vị 0,49, lớn nhất 0,58 cm | Đạt | `ue_do/truot.json` |
| Trượt chân khi chạy thẳng 320 cm/s | nhỏ | trung vị 0,46, p90 0,70 cm; hai lần vượt 1 cm (2,13 và 13,5 cm) sát lúc chuyển động tác | Đạt | `ue_do/truot.json` |
| Tay và chân | giữ hướng hợp lý | đúng ở idle, đi, chạy, 5 đòn, chém mạnh, nhảy, chống kiếm | Đạt bằng mắt | `tong_anh_ue.png`, `phim_30_khung.png` |

## Vấn đề còn lại

- Lúc đang quay hướng, chân trượt tới 5,5 cm (video trên đảo, `ue_phim/truot.json`). Clip đi chỉ có hướng thẳng, chưa có clip xoay người.
- Nhảy khi đang chạy: chân trái từng chìm 11 cm trong khoảng 0,07 s. Mã đã sửa, đo lại ở A14.
- Váy cắt nhẹ đùi ở SlashHeavy và Jump, đã ghi ở A09.
