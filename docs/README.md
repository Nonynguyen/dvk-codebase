# Đảo Vọng Kiếm: tài liệu bàn giao

Cập nhật 25-12-2026, sau khi thêm chuỗi đòn mới, lướt né và hiệu ứng chém. Dành cho lập trình viên hoặc phiên Claude tiếp nhận dự án. Cấu trúc thư mục và cách chia repo cập nhật 30-12-2026.

**Dự án là gì:** demo góc nhìn thứ ba trên đảo trung cổ, làm bằng Unreal Engine 5.9, C++. Người chơi là nữ hiệp sĩ, đi từ bờ đá qua rừng già tới đồng gươm giáo và sân lâu đài đổ nát, khoảng 367 m. Dự án cá nhân, dùng làm portfolio.

**Đang ở đâu:** chơi được từ đầu tới cuối, đã đóng gói. 13 trên 26 thẻ công việc đạt. Đang làm hiệu ứng lửa cho đòn đánh. **Bản đóng gói 25-12** đã có chuỗi 4 đòn, lướt né, lửa và tiếng; còn một lỗi văng do card chưa rõ nguyên nhân, xem 04. Ngoài việc được giao, không tự chạy tiếp mục nào chủ dự án đã bảo dừng.

## Đọc gì trước

| Tệp | Nội dung | Đọc khi |
|---|---|---|
| Tệp này | Tổng quan, việc hay làm, luật an toàn | Luôn đọc |
| [CAI_DAT.md](CAI_DAT.md) | Kéo 3 repo về, cài phần mềm, khai báo máy | Máy mới |
| [CAU_TRUC.md](CAU_TRUC.md) | Thứ gì ở đâu, thuộc repo nào, bảng đường dẫn cũ sang mới | Tìm hoặc thêm tệp |
| [giao/README.md](giao/README.md), [riu/README.md](riu/README.md) | Cây giáo, cây rìu và động tác của chúng | Đụng tới giáo, rìu |
| [lang/README.md](lang/README.md) | Làng chợ cháy, chiến trường, cầu tàu, mini map: cách dựng lại, kết quả, việc còn lại | Đụng tới làng |
| [04_TRANG_THAI.md](04_TRANG_THAI.md) | Đã xong gì, còn lỗi gì, làm tiếp theo thứ tự nào | Trước khi nhận việc |
| [01_KIEN_TRUC.md](01_KIEN_TRUC.md) | Mã C++, điều khiển, camera, chuỗi đòn, tự chỉnh đồ họa | Sửa cách chơi |
| [02_QUY_TRINH.md](02_QUY_TRINH.md) | Lệnh biên dịch, nhập tài nguyên, dựng map, đo, đóng gói | Chạy bất cứ thứ gì |
| [03_TAI_SAN.md](03_TAI_SAN.md) | Nhân vật, animation, texture, cảnh, âm thanh, bản quyền | Sửa hình ảnh, âm thanh |
| [06_HIEU_UNG_VA_COMBO.md](06_HIEU_UNG_VA_COMBO.md) | Chuỗi 4 đòn, lướt né | Đụng tới clip đòn đánh hoặc lướt |
| [../vfx/README.md](../vfx/README.md) | **Hiệu ứng: nét chém, lửa, tiếng, mockup; thêm vũ khí, thêm nguyên tố** | Đụng tới hiệu ứng |
| [05_LOI_DA_GAP.md](05_LOI_DA_GAP.md) | Bẫy đã mất thời gian và cách tránh | Khi gặp lỗi lạ |

**Thứ tự cho phiên mới:** tệp này → 04 → 06 → tệp của mảng sắp làm trong `knowledge-base/`, đọc kỹ mục "Đã thử và bỏ".

**Cách làm và bài học dùng lại được** (ghép animation, sơn màu, bake, UE...): [../knowledge-base/README.md](../knowledge-base/README.md).

Nếu tài liệu khác trong dự án nói khác bộ này, tin bộ này cho trạng thái tới 25-12-2026, rồi kiểm lại bằng tệp thật. `pipeline/BACKLOG.md` là nhật ký theo giờ, phần đầu có dòng đã cũ.

## Bản chơi được

Các bản trong `Build/` không nằm trong git; chỉ có ở máy đóng gói (thư mục cũ `dao-vong-kiem/Build`).

| Bản | Đường dẫn | Dùng để |
|---|---|---|
| Shipping, đã nén | `Build/DaoVongKiem_Shipping_20261225_v2.zip` (615 MB) | Gửi sang máy khác |
| Shipping | `Build/dvk_20261225_1617_ship/Windows/DaoVongKiem.exe` | Nguồn của tệp zip |
| Development | `Build/dvk_20261225_1548_deve/Windows/DaoVongKiem.exe` | Chơi thử, đo, chạy bài thử; có log |
| Từ editor, cầm kiếm | `Choi_Kiem.bat` | Thử nhanh, không cần đóng gói |
| Từ editor, cầm giáo | `Choi_Giao.bat` | Cùng dự án, thêm cờ `-DVKGiao` |
| Phòng thử animation | `Thu_Animation.bat` | Xem từng động tác và lướt né trên map phẳng; `Thu_Animation.bat -DVKGiao` để cầm giáo |
| Hiệu ứng chém | `Thu_Heavy_FX.bat` | Đảo, có `-DVKHeavyFX`: thêm hiệu ứng chém mạnh bản thử |
| Trang chọn lửa | `kit/reports/FX_HEAVY/mockup_lua/index.html` | Chỉnh hiệu ứng trong trình duyệt |

Hai bản cũ 0104 và 0118 đã xóa ngày 24-12-2026; manifest còn ở `kit/reports/A23/01/ban_cu/`.

## Bản đồ thư mục

```
dvk/                 repo dvk-codebase
  game/DaoVongKiem/  dự án UE: Source (C++), Shaders, Config, Content/DVK/V2 (đảo, kiếm), Content/DVK/Giao
  vfx/               hiệu ứng: tài liệu, mockup, nguồn ảnh (mã C++ ở game/.../Source/DVKFXCore, DVKFire, DVKWeather)
  audio/             tiếng và script sinh tiếng
  pipeline/          script tự động
    ue_final/        nhập tài nguyên, dựng map, biên dịch, khóa UE
    ue_giao/         nhập và thử bộ giáo
    dong_goi/        đóng gói, thử và đo bản đóng gói
    progress/        bảng tiến trình (Xem_Tien_Trinh.bat, http://127.0.0.1:8765)
  kit/               đề bài: 26 thẻ (tasks), ảnh mẫu (reference), báo cáo (reports), trạng thái (state)
  docs/              bộ tài liệu này
  knowledge-base/    quy trình và bài học dùng lại cho dự án khác
  graphify-out/      bản đồ mã
  models/            repo dvk-model
  anims/             repo dvk-anim
  Build/, Luu_tu_nhap/   sinh ra khi chạy, không vào git
```

Bản khối thô ban đầu (mock) không được đưa sang repo này.

## Ba việc hay làm

Chạy trong Git Bash. Chi tiết ở [02_QUY_TRINH.md](02_QUY_TRINH.md).

```bash
cd <gốc repo>
export MSYS_NO_PATHCONV=1

# 1. Sửa C++ xong
bash pipeline/ue_final/bien_dich.sh            # phải thấy "Result: Succeeded"

# 2. Sửa cách rải cảnh hoặc ánh sáng xong
bash pipeline/ue_final/re_map.sh b2_troi b5_canh b6_kiem_sau

# 3. Đóng gói
touch pipeline/dong_goi/DUOC_COOK
bash pipeline/dong_goi/dong_goi.sh Development   # hoặc Shipping
rm pipeline/dong_goi/DUOC_COOK
```

## Luật an toàn

1. **Chỉ đọc:** `E:\Model\...` (nhân vật gốc) và bộ clip gốc của đề bài.
2. **Một lượt UE mỗi lúc**, qua `pipeline/ue_final/khoa.sh`. Hai tiến trình cùng ghi `Content` sẽ làm hỏng tài nguyên. Nhiều phiên có thể cùng làm: so giờ sửa tệp trước khi ghi.
3. **Không đóng ứng dụng chủ dự án đang mở**: Blender, Painter, Unreal Editor, cửa sổ game. Chỉ tắt tiến trình do mình mở, theo PID, không theo tên.
4. **Commit trước khi đè.** Tệp nhị phân (`.blend`, `.spp`, `.uasset`) không gộp được: hai người đừng sửa cùng một tệp, khóa bằng `git lfs lock <tệp>`.
5. **Không gửi gì ra ngoài.** Không ghi token, mật khẩu, thông tin cá nhân vào báo cáo.
6. **Chỉ ghi "đạt" khi có bằng chứng** trong `kit/reports/`. Chưa thử thì ghi chưa thử.

## Chủ dự án muốn làm việc thế nào

- Trả lời bằng tiếng Việt, ngắn gọn.
- Bám sát concept art trong `kit/reference/images/`. Kiểm ảnh thì mở ảnh cho chủ dự án xem.
- Việc theo gu (hiệu ứng, cảm giác đòn): làm mockup cho chọn trước, chốt rồi mới đưa vào game.
- Tự quyết các việc nhỏ, không xin duyệt từng bước. Khi chủ dự án bảo dừng mục nào thì dừng hẳn mục đó.
