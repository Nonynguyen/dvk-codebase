# Quy tắc chung cho mọi agent (23-12-2026)

Chủ dự án bảo làm end to end, không xin duyệt nữa. Tự quyết theo phiếu và concept, ghi quyết định vào báo cáo. Người điều phối chốt PASS.

1. **UE chạy một lượt mỗi lúc.** `bash pipeline/ue_final/khoa.sh lay <ten>` rồi mới mở UE, `khoa.sh nha <ten>` ngay khi xong, kể cả khi lỗi. Mỗi lần giữ dưới 4 phút; việc dài thì tách lượt. Không xóa khóa của người khác. Git Bash phải `export MSYS_NO_PATHCONV=1`.
2. Trước mỗi lượt UE, kiểm không có cửa sổ `DaoVongKiem` nào đang mở. Không đóng UnrealEditor PID 27568, Blender đang mở `hair test`, Painter.
3. **C++ trong Source/ chỉ người điều phối sửa và biên dịch.** Cần đổi thì gửi đoạn mã đề xuất.
4. Blender chạy nền, tối đa một tiến trình mỗi agent, `-t 4`. Painter chỉ agent A03 dùng.
5. Nguồn chỉ đọc: `E:\Model`, bộ clip gốc của đề bài. Không gửi gì ra ngoài, không ghi token hay thông tin cá nhân vào báo cáo.
6. Không đè tệp đang dùng khi chưa sao lưu. Không sửa `kit/state/status.json`. Bằng chứng nằm trong `kit/reports/Axx/<lần mới>/`, theo `kit/templates/report.md`. Chưa thử thì ghi chưa thử.
7. Lệnh đo chia nhỏ, mỗi lệnh khoảng một phút.
8. Thay đổi so với phiếu mà chủ dự án đã chọn: C++ thay Blueprint; chuột trái là chuỗi 5 đòn (mỗi lần bấm một nhát, giữ chuột chỉ một nhát); chạy 320 cm/s; giữ vết sẹo trên lưng.
