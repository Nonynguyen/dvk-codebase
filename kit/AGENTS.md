# Đảo Vọng Kiếm, hướng dẫn thực hiện

## Kết quả cần tạo

Một demo chơi được trên đảo trung cổ bằng UE 5.9, góc nhìn thứ ba. Di chuyển từ bờ đá qua rừng già đến đồng cỏ đầy gươm giáo và sân lâu đài đổ nát. Giữ đúng nữ hiệp sĩ do chủ dự án cung cấp. Búi tóc thấp bằng hair card, vài lọn rơi, giáp vai lộ rõ, cầm kiếm một tay và chém một đòn tại chỗ. Không triển khai kẻ địch, sát thương, nhiệm vụ, khóa cửa, kho đồ hay nội thất. Màu hiện thực sau mưa, tháp gãy lệch, rêu và cỏ úa. Chỉ dùng tài nguyên được phép.

## Đọc trước khi thay đổi

1. Xác định đúng thư mục gói chứa tệp này, đúng thư mục sản xuất và dự án .uproject. Không coi thư mục giải nén là thư mục dự án. Tìm đúng hair test.blend trong phạm vi đã cấp. Nếu thiếu bản gốc, không tự thay bằng người mẫu khác. Ghi yêu cầu cấp đúng tệp hoặc dự án. Với dự án mới, dùng thư mục làm việc đã được giao.
2. Đọc reference/source.json và reference/meshes.csv. Số liệu chỉ là mốc dữ liệu gốc trước modifier. Không dùng chúng như thống kê runtime. Kiểm tra lại trong Blender 5.2. Xem reference/images/concept.png, map.png, hero.png, chains.png, sword.png và pipe.png. Hai ảnh lưới chỉ minh họa hình khối, đã lược tóc và hai bộ phận cần rà vị trí.
3. Kiểm tra trực tiếp các công cụ MCP có trong phiên. Chỉ dùng tên và tham số được công cụ cung cấp. Không tự kết nối vào địa chỉ suy đoán, tự cài plugin hoặc thay đổi quyền. Nếu thiếu một thao tác, dùng giao diện, CLI hoặc API được phép có sẵn. Nếu không làm được, ghi đúng bước còn thiếu. Với Painter, dùng templates/painter_request.md khi thiếu công cụ điều khiển.
4. Giữ nguyên tệp gốc. Xác nhận trạng thái chưa lưu của ứng dụng. Không đóng hay ghi đè công việc đang mở của người khác. Tạo bản làm việc có số phiên bản, lưu bản trước khi thay đổi phá hủy hoặc nhập lại skeleton. Nếu sửa .uasset, dùng Editor hoặc công cụ phiên bản tương ứng. Không đổi tên .uasset ngoài Editor.
5. A01 phải ghi đường dẫn dự án và bản làm việc được chọn vào báo cáo riêng trong reports/A01. Giữ thông tin máy cục bộ ở đó. Không ghi token hoặc mật khẩu vào báo cáo. Không phát hành, trả phí hay gửi tệp bên ngoài.

## Vòng thực hiện

- Từ thư mục này, chạy `python tools/next_task.py`. Nếu thiếu Python, đọc state/status.json và plan.json theo thứ tự, chọn việc ACTIVE còn hợp lệ hoặc việc TODO hay REWORK đầu tiên có đủ phụ thuộc PASS. Đọc đúng tasks/Axx.md trước khi thao tác.
- Cập nhật riêng mục đang làm sang ACTIVE. Khi tiếp tục, đọc báo cáo gần nhất và so phiên bản trước khi tạo mới. Việc đã có đúng tên và đúng chức năng thì kiểm tra và dùng lại. Không nhân đôi nhân vật, context input, socket, nguồn âm, vật liệu hoặc actor rải cảnh.
- Làm 5 bước của phiếu. Mặc định làm lần lượt cho một người. Nếu thao tác có thể làm đổi bối cảnh đã chốt hoặc ghi đè sản phẩm khác, dừng đúng thao tác đó và nêu tùy chọn cần quyết định.
- Sau mỗi thay đổi, lưu, mở lại hoặc chạy thử đúng ứng dụng. Đặt báo cáo theo templates/report.md tại reports/Axx/01/report.md. Đổi 01 thành 02, 03 cho lần sau. Kèm ảnh, số đo, log hoặc video thực tế. Không dựng cảnh minh họa để thay bằng chứng.
- Cập nhật state/status.json. Giữ đủ 26 khóa, đúng kiểu dữ liệu và trạng thái. Ví dụ giả định ở templates/report_example.json chỉ minh họa một khóa. Tuyệt đối không dùng cả tệp mẫu để thay tệp trạng thái.
- TODO là chưa làm. ACTIVE đang thực hiện. BLOCKED thiếu đầu vào hoặc khả năng, ghi nguyên nhân và một việc cụ thể giúp gỡ. REWORK cần sửa hoặc thử lại. PASS đòi hỏi hoàn tất kiểm tra, đúng đầu ra, có tóm tắt và bằng chứng thật nằm dưới reports/<mã>/.
- Mỗi mục có status, summary và evidence là mảng đường dẫn tệp tương đối, ví dụ ["reports/A01/01/report.md","reports/A01/01/audit.json"]. Giữ bản lưu trước khi sửa JSON. Chạy lại công cụ sau khi cập nhật. Công cụ chỉ kiểm tra thứ tự và sự tồn tại của tệp, không đọc hiểu hoặc phê duyệt chất lượng. Xem lại toàn bộ dòng REVIEW trước khi chốt.
- Nếu nguồn thay đổi, đánh REWORK cho việc bị tác động và kiểm tra lại các việc phụ thuộc. Khi bị chặn, tiếp tục việc có đủ điều kiện. Không dùng kết quả tạm thay đầu ra bắt buộc. Chỉ hỏi người giao khi có quyết định thực sự thiếu hoặc khi đúng dữ liệu, công cụ hay quyền còn thiếu cản phần việc.
- Kết thúc phiên bằng mã việc hoàn tất, đường dẫn đầu ra, kết quả đo, phần chưa thử, việc bị chặn và mã kế tiếp. Bản build chỉ được gọi là đạt khi khớp báo cáo A24–A26.

## Quy ước thư mục và dữ liệu

- Tại gốc repo, `models/<nhóm>/{blender,painter,fbx,textures}` giữ nguồn và thành phẩm của model, `anims/<vũ khí>/{blender,fbx}` giữ animation. Bảng ánh xạ ở `docs/CAU_TRUC.md`.
- Trong Unreal, dùng /Game/DVK/Maps, Character, Anim, Blueprints, Input, Materials, Environment, Audio và Test dưới /Game/DVK. Tên chính là LV_DaoVongKiem, BP_Knight, ABP_Knight, GM_DVK, IMC_DVK, SK_NuHiepSi, SM_KiemVong, Sword_R và AM_Slash.
- Gốc thành ở X=0, Y=0. X dương về bắc, Y dương về đông. reference/route.csv là dữ liệu dự kiến, không phải bản đồ đã tạo. 18 điểm dùng cm, cao độ lấy theo mặt đất. Không nhân thêm 100. Các mốc 1–5 là P01, P06, P10, P14, P18. Khoảng 367 m chiếu bằng. Khi dựng thực tế, lưu thay đổi tại route_asbuilt.csv.
- Blender kiểm tra bằng khối 1 m, UE đo 100 cm. Painter dùng DirectX và mẫu Unreal Engine (Packed). Đặt tên ổn định T_<Set>_BC (bật sRGB), T_<Set>_N (Normalmap), T_<Set>_ORM (tắt sRGB, R là AO, G là Roughness, B là Metallic). Tóc dùng alpha riêng, mask dùng dữ liệu tuyến tính. Có thể dùng mẫu tùy chỉnh để đạt đúng tên và kênh. Dùng lại đường dẫn nhập đầu tiên.
- Không sao chép nguyên mẫu, bản đồ, nhân vật hoặc dữ liệu từ trò chơi tham chiếu. Hình ảnh trong reference là hướng dẫn mỹ thuật và sơ đồ. Không đặt ảnh minh họa làm cảnh thay cho lưới 3D.

## Ba tiện ích cục bộ

Dùng Python 3.9 trở lên cho next_task.py và frame_stats.py. Dùng Python bên trong Blender cho audit_blender.py. Lệnh tính từ thư mục gói, thay đường dẫn mẫu bằng giá trị thật. Nếu lệnh blender không nằm trong PATH thì dùng đúng trình thực thi của Blender tương thích. Khi chạy PowerShell với đường dẫn chương trình có dấu cách, dùng toán tử gọi & trước đường dẫn đã đặt trong ngoặc kép.

```text
python tools/next_task.py
blender -b --factory-startup --disable-autoexec "D:/DuAn/hair test.blend" --python-exit-code 1 -P tools/audit_blender.py -- reports/A01/01/audit.json
python tools/frame_stats.py reports/A24/01/P06.csv
```

Công cụ kiểm kê chỉ đọc dữ liệu đã lưu, không lưu lại cảnh. Báo cáo JSON phải là tệp mới. Chạy nền sẽ không thấy thay đổi chưa lưu của phiên đang mở. Nếu dùng MCP đọc cảnh đang mở, ghi rõ phiên bản và xuất số liệu tương đương. Đường dẫn báo cáo không được trỏ vào tệp nguồn.

Mỗi tệp đo có tiêu đề frame_ms, một thời lượng khung hình thực bằng mili giây trên mỗi dòng. Bắt đầu sau khi tải ổn. FPS trung bình bằng số khung chia cho tổng thời lượng tính bằng giây. P95 lấy phần tử thứ ceil(0,95 × N) theo thứ tự tăng dần, đánh số từ 1. Chỉ tiêu thử là ít nhất 30 giây, FPS trung bình từ 60 và P95 tối đa 16,7 ms. Đo riêng P06, P14 và P18. So cùng cấu hình và build. Không có tệp kết quả mẫu hoặc số đo giả trong gói.

## Tài nguyên ngoài gói

Gói hướng dẫn không chứa tệp .blend gốc, bộ ảnh liên kết gốc, dự án Unreal, plugin MCP, bộ hoạt ảnh, âm thanh hay phần mềm thương mại. Tệp gốc cần được đọc từ dự án được phép. Nếu thiếu tài nguyên, đối chiếu lựa chọn thay thế trong từng phiếu trước khi yêu cầu người giao hỗ trợ.

## Xử lý khi chỉ có một phần công cụ

Nếu A03 đang chờ Painter, lưu riêng kết quả phép thử hình học. A04 dùng được khối có sẵn trong UE. Khi tới A16, nếu chưa có cấu hình FBX tĩnh đã xác minh, thực hiện riêng hai bước đầu của A03 để đo khối và hướng trước khi thay nền. Việc này không làm A03 tự động đạt. Nếu không truy cập được UE, giữ các phần Blender đã hoàn thành, lưu tệp thử và ghi rõ kết quả còn phải kiểm tra ở UE.

A10 có thể gắn kiếm thử vào Blueprint thử nghiệm. Đến A14, nếu BP_Knight đã tồn tại, cập nhật chính Blueprint đó và xác nhận chỉ có một kiếm. Khi A15 đặt Notify mà chưa có âm ở A22, kiểm tra bằng log trước, rồi kiểm tra lại bằng tai lúc đã gắn âm. A25 có thể kiểm tra phần chức năng trong lúc A24 đo hiệu năng. Nếu phải đổi bản chạy thì kiểm tra lại các kết quả bị ảnh hưởng trên bản cuối.
