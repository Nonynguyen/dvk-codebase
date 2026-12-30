# Cài đặt trên máy mới

## 1. Phần mềm

| Thứ | Ai cần |
|---|---|
| Git, Git LFS, Git Bash | mọi người |
| Unreal Engine 5.9, Visual Studio 2022 Build Tools (C++) | chạy hoặc sửa game |
| Blender 5.2 | model, anim |
| Substance Painter 9.1.1 | sơn texture |
| Python 3.12, `pip install -r docs/requirements.txt` | chạy script |
| ffmpeg | làm video, ảnh ghép |
| graphify | không bắt buộc; bản đồ mã, `Xem_Graph.bat` |
| [SubstancePainterMCP](https://github.com/elliezu/SubstancePainterMCP), commit `e382927` | không bắt buộc; chỉ khi điều khiển Painter bằng script |

## 2. Kéo về

```bash
git lfs install
git clone <địa chỉ dvk-codebase> dvk
cd dvk
bash lay_ve.sh            # cả model và anim
bash lay_ve.sh anim       # hoặc chỉ một repo
```

- Chỉ chơi hoặc sửa code: **không cần** `models/`, `anims/`. Tài nguyên đã nhập nằm sẵn trong `game/DaoVongKiem/Content`.
- Làm anim: cần cả hai, vì file anim dùng rig và texture ở `models/`.
- Đặt thư mục ở đường dẫn **không có dấu cách**, ví dụ `D:\dvk`. Script `.sh` chưa thử với đường dẫn có dấu cách.

## 3. Tệp nặng không tải mặc định

Tài khoản GitHub Free chỉ có 10 GB băng thông LFS mỗi tháng, tính chung cả team. Vì vậy `models/.lfsconfig` bỏ qua tệp Painter (`.spp`) và ảnh nguồn (`nguon/`). Cần tệp nào thì kéo riêng tệp đó:

```bash
cd models
git lfs pull --include="nhan-vat/painter/Knight.spp" --exclude=""
```

Tệp chưa kéo chỉ là một tệp chữ vài trăm byte; mở bằng Painter sẽ báo hỏng.

## 4. Khai báo máy

Nếu phần mềm không ở chỗ mặc định, tạo hai tệp ở gốc repo (git bỏ qua chúng):

`moi_truong_rieng.bat`
```bat
set "DVK_UE=D:\UE_5.9"
```
`moi_truong_rieng.sh`
```bash
export DVK_UE="D:/UE_5.9"
```

| Biến | Mặc định |
|---|---|
| `DVK_UE` | `C:\Program Files\Epic Games\UE_5.9` |
| `DVK_BLENDER` | `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` |
| `DVK_PAINTER` | `C:\Program Files\Adobe\Adobe Substance 3D Painter\Adobe Substance 3D Painter.exe` |
| `DVK_SP_MCP` | thư mục SubstancePainterMCP, mặc định `../tools/SubstancePainterMCP` |

Chạy thẳng một script `.py` (không qua `.sh`) thì phải tự đặt các biến này trong môi trường Windows.

## 5. Chạy thử

Bấm `Choi_Kiem.bat` hoặc `Choi_Giao.bat`. Lần đầu nó tự biên dịch C++ rồi mới mở game; Unreal còn dựng shader nên sẽ lâu.

## Lưu ý an toàn

`Config/DefaultRemoteControl.ini` bật Remote Control và cho chạy Python từ xa để công cụ tự động điều khiển editor. Mở editor là máy có một cổng nhận lệnh không cần mật khẩu. Đừng mở cổng đó ra mạng ngoài; không dùng thì xóa tệp này trên máy mình.
