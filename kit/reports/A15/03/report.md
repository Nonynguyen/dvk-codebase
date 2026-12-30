# A15 / 03 / 2026-12-23

- Trạng thái: PASS. Người điều phối viết mã và chạy thử.
- Môi trường: UE 5.9, `-game`, map `LV_DaoVongKiem_V2`, đứng tại P14. Phím do trình thử bấm qua `PlayerController::InputKey`.
- Khác phiếu: C++ thay Blueprint (`ADVKKnight::OnSlash`, montage động). Chủ dự án yêu cầu bấm chuột trái liên tục thì nối chuỗi 5 đòn; mỗi lần bấm vẫn chỉ ra một nhát.

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Chém khi đứng | 10 lần bấm, 10 nhát | 10/10, không kẹt cờ | Đạt | `slash_test.csv` |
| Chém khi đang đi | 10 lần bấm, 10 nhát | 10/10, không kẹt cờ | Đạt | `slash_test.csv` |
| Mốc đỉnh chém | một lần mỗi đòn | 21 lần / 21 đòn | Đạt | `ue.log` |
| Giữ chuột 3 giây | 1 nhát | phát 1, kết thúc 1 | Đạt | `ue.log` |
| Bấm dồn | không chồng đòn | 8 lần bấm ra 3 nhát nối tiếp đúng chuỗi | Đạt | `ue.log` |
| Ngắt giữa đòn | vẫn đi tiếp | cờ chém về 0, đi tiếp 212 cm | Đạt | `ue.log` |
| Thiếu montage | không khóa điều khiển | cờ chém về 0, đi tiếp 170 cm | Đạt | `ue.log` |
| Thứ tự chuỗi | 1, 2, 3, 4, 5 rồi về 1 | đúng khi đứng và khi chạy | Đạt | `../../A14/01/dieu_khien.log` |
| Clip sau lưng và bên | có | 5 đòn quay từ sau và từ bên | Đạt bằng mắt | `../../A14/01/dieu_khien.mp4` |

## Vấn đề còn lại

- Lượt trước (`../02`) báo giữ chuột ra 2 nhát: bộ đếm cũ tính nhầm clip dừng bước. Bộ đếm mới chỉ đếm đòn chém.
- Tiếng vút kiểm ở A22.
