# Thêm hiệu ứng cho một vũ khí mới

Dùng cho rìu, giáo và các món sau. **Quy trình này chưa được chạy thử với vũ khí thứ hai**; gặp chỗ sai thì sửa ngay tệp này.

## Cần có trước

- Lưới vũ khí, gốc toạ độ ở chỗ cầm, trục Z dọc theo cán, đỉnh ở phía lưỡi.
- Xương để gắn trên bộ xương nhân vật.
- Clip đòn đánh đã vào `/Game/DVK/V2/Anim`.

## Các bước

1. **Chép hồ sơ.** `DVKWeaponFX_Kiem.cpp` thành `DVKWeaponFX_Riu.cpp`, đổi tên hàm, khai hàm đó trong `DVKWeaponFX.h`.
2. **Khai lưỡi.** `Bone`, `Root`, `Tip`. Hai điểm tính theo chiều cao lưới, từ gốc toạ độ.

   | Vũ khí | Gợi ý bắt đầu | Lưu ý |
   |---|---|---|
   | Kiếm | (0, 0, 0,16) tới (0, 0, 1) | đang dùng |
   | Giáo | (0, 0, 0,8) tới (0, 0, 1) | lưỡi ngắn nên nét chém mảnh; đo lại trên lưới |
   | Rìu | hai đầu của cạnh bén, có X hoặc Y | cạnh bén lệch khỏi cán |

3. **Đọc mốc đòn từ clip.** `Trail`, `Cut`, `Peak`, `End` theo khung 30/giây. Log `NetChem <clip>` báo độ dài và chỗ gãy của đường lưỡi.
4. **Gắn nguyên tố** (`FDVKElementSet`): mỗi đòn trỏ tới một nhát, đánh số từ 0. Quét dùng `Path`, xoay dùng `Ring`, đâm dùng `Lance`. Lửa: chép `KiemLua()`.
5. **Chọn nhịp** (`FDVKBeat`). Vũ khí nặng: nén lâu, khựng lâu.
6. **Tiếng.** Vũ khí: `xe`, `dap`, `tan`. Nguyên tố: `chay` lúc bật, và `vu<số nhát>` cho từng nhát. Thiếu nhóm nào thì chỗ đó im lặng, không báo lỗi; dòng log `HeavyFX bat` ghi số tiếng nạp được.
7. **Nối vào nhân vật.** Dòng `FDVKHeavyFX::Make(this, DVKWeaponFX_Kiem())` trong `DVKKnight.cpp`. Game hiện chỉ cầm một vũ khí; **đổi vũ khí lúc đang chơi chưa có**.
8. **Làm mockup cho chủ dự án chọn** trước khi chốt số: [net-chem-va-mockup](../knowledge-base/net-chem-va-mockup.md).
9. **Ghi số đã chốt** vào `VU_KHI_<TÊN>.md`, theo mẫu [VU_KHI_KIEM](VU_KHI_KIEM.md).

## Giới hạn hiện tại

- Phần đỏ lên là phần lưới nằm giữa hai điểm của lưỡi, tính theo đoạn thẳng. Đầu rìu to bản có thể đỏ không đều **(chưa kiểm)**.
- Mỗi vũ khí đang mang một nguyên tố.
- Component vũ khí trên nhân vật vẫn tên `Sword`.

## Kiểm sau khi sửa lõi

Sửa gì trong `DVKFXCore/`, `DVKFire/` hoặc `DVKHeavyFX*.cpp` thì kiếm phải ra như cũ. Quay hai lượt trước khi sửa để biết độ lệch tự nhiên:

```bash
bash pipeline/ue_final/bam_quay.sh truoc1 caps manh chay    # trước khi sửa
bash pipeline/ue_final/bam_quay.sh truoc2 caps manh chay    # lặp lại
bash pipeline/ue_final/bam_quay.sh sau caps manh chay       # sau khi sửa và biên dịch
python -X utf8 pipeline/ue_final/bam_so.py caps_truoc1 caps_sau caps_truoc2
```

Cờ `-DVKFXBam` ghi số đỉnh, nhịp, tiếng của từng khung vào log. Số đỉnh, nhịp, tiếng phải lệch 0.
