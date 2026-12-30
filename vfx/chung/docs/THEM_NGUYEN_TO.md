# Thêm một nguyên tố mới (băng, sét, độc...)

**Chưa chạy thử với nguyên tố thứ hai**; gặp chỗ sai thì sửa ngay tệp này.

## Nguyên tắc

Code đánh đấm (`DVKHeavyFX*`) chỉ gọi nguyên tố qua `FDVKElementFX` trong `Source/DVKFXCore/DVKElementFX.h`. Nguyên tố mới không cần sửa code đánh đấm, cũng không đụng tới lửa.

## Các bước

1. **Chọn hình bằng mockup trước.** Xem [net-chem-va-mockup](../knowledge-base/net-chem-va-mockup.md). Ảnh nền chụp từ game dùng lại được.
2. **Tạo module** `Source/DVK<Tên>/` ngang hàng `DVKFire`, phụ thuộc `DVKFXCore`. Khai trong `.uproject` (`PostConfigInit` nếu có shader) và trong hai tệp `.Target.cs`.
3. **Viết lớp** kế thừa `FDVKElementFX`:

   | Hàm | Lửa làm gì ở đó |
   |---|---|
   | `Tick` | ghi vị trí lưỡi, chạy hạt |
   | `Warm` | lưỡi nóng dần trước nhát chém |
   | `Sweep` | rải lửa theo đường chém |
   | `Cancel` | đòn bị ngắt, thôi nóng |
   | `SetIdle` | cháy nhẹ khi đứng yên, lan từ mũi xuống |
   | `Kick` | giật khung hình ở đòn kết |
   | `SpreadTime` | số giây lan, để tiếng kéo theo |

4. **Tạo struct số chọn được** kiểu `FDVKFireLook`.
5. **Khai cho từng vũ khí** một `FDVKElementSet`: hàm tạo, các nhát, tiếng.
6. **Tài liệu:** tạo `vfx/<tên>/docs` và `vfx/<tên>/knowledge-base`, thêm một dòng vào [vfx/README.md](../../README.md).

## Chưa có, sẽ phải thêm

- **Đổi nguyên tố lúc đang chơi.** Mỗi vũ khí đang khai một nguyên tố; Caps Lock chỉ bật tắt.
- **Hai lượt vẽ cùng lúc.** Mỗi nguyên tố có bộ đệm riêng thì tốn thêm GPU; lửa hiện tốn khoảng 2 ms.
- **Stencil 1 (người), 2 (vũ khí) do lửa đặt.** Nguyên tố khác cũng cần thì chuyển phần đó lên chỗ chung.
- Tên `dvk.Lua` và dòng log "Lua vu khi" trong `DVKHeavyFX.cpp` còn mang chữ lửa.
