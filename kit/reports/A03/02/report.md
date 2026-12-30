# A03 / 02 / 2026-12-23

- Trạng thái đề xuất: **BLOCKED**, chưa PASS. Phần hình học và UE xong; phần Painter chưa làm được. Agent Claude thực hiện. Chưa sửa `status.json`.
- Công cụ: Blender 5.2.2 không cửa sổ, UnrealEditor-Cmd 5.9 với `DaoVongKiem.uproject`, Painter 9.1.1 (chỉ đọc trạng thái).
- Lý do dừng Painter: `sp91.busy()` trả `dirty: True` trên `Knight.spp` ở cả ba lần hỏi, lần cuối khoảng 22:31. Không lưu, không đóng. `Knight.spp` trên đĩa giữ nguyên SHA-256 `b6fab72c...`.

## Ảnh texture là ảnh thay thế, không phải Painter xuất

`T_Test_BC/N/ORM.png` do `pipeline/a03/2_anh_thay_the.py` vẽ ra, đúng tên, kênh và thư mục mà Painter sẽ xuất. Chúng chứng minh khâu nhập, nối kênh và nhập lại trong UE. Chúng không chứng minh Painter xuất đúng, và không thay cho `Test.spp`.

## Đã tạo

- `models/moi-truong/fbx/Test/`: `SM_Test_Khoi1m.fbx`, `SM_Test_Tuong.fbx`, `SM_Test_Giap.fbx`. Nguồn: `models/ban-tho/blender/Test_A03.blend`; giáp lấy từ `giap_ba_vai_low` trong `Knight_v004.blend` (chỉ đọc).
- `/Game/DVK/Test/`: `MI_Test`, `M_Test`, 3 texture, 3 lưới, map `LV_A03` (khóa đèn và máy), vật liệu phụ cho dấu và đinh.
- Script: `pipeline/a03/` (1_luoi, 1b_giap, 2_anh_thay_the, 3_ue, chay_ue.sh, 4_painter).
- Quay lại bản trước: xóa trong Editor các tài nguyên ở `/Game/DVK/Test` trừ `SM_AxisTest` (có từ trước).

## Phép thử

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Bằng chứng |
|---|---|---|---|---|
| Cạnh khối 1 m trong UE | 100 ± 1 cm | 100,0 x 100,0 x 100,0 cm | Đạt | `log/ue_buoc1.json` |
| Mặt trước | dấu mũi tên ở +X, chỉ lên | mũi tên đỏ ở X = 48 cm (khắc chìm 2 cm), Z 20 đến 82 | Đạt | `khoi_truoc_dinh.png` |
| Đỉnh | dấu cộng ở +Z | dấu cộng xanh ở Z = 98 cm (khắc chìm 2 cm) | Đạt | như trên |
| Mảng tường | 30 x 200 x 200 cm, có UV | 30,0 x 200,0 x 200,0 cm, chữ F không bị lật gương | Đạt | `nham_025.png` |
| Giáp vai thử | 17,70 x 15,25 x 12,44 cm theo Blender | 17,704 x 15,251 x 12,437 cm | Đạt | `giap_blender.json`, `log/ue_buoc1.json` |
| Vết nổi không lõm | bóng cùng phía với khối thật | ba đinh vẽ bằng normal bắt sáng giống hai đinh khối thật đặt xen giữa | Đạt với ảnh thay thế | `nham_025.png` |
| Đổi nhám 0,25 lên 0,75 | chỉ dải sơn đổi phản xạ | chênh sáng tối trong dải giảm từ 183 xuống 25 (thang 255); ngoài dải lệch 0 | Đạt với ảnh thay thế | `so_sanh.png`, `so_sanh_anh.json` |
| Không sinh texture trùng | số lượng không đổi | xem bảng dưới | Đạt | `log/ue_buoc2.json` |
| Test.spp và xuất từ Painter | có tệp, xuất hai lần | chưa chạy | **Thiếu** | |

## Số tài nguyên

| Thời điểm | Tổng trong Test | Texture2D trong Test | Texture2D toàn /Game/DVK |
|---|---|---|---|
| Trước khi nhập | 1 | 0 | 90 |
| Sau lần nhập đầu (nhám 0,25) | 15 | 3 | 93 |
| Trước lần hai | 15 | 3 | 93 |
| Sau lần hai (nhám 0,75) | 15 | 3 | 93 |

Danh sách đường dẫn trước và sau lần hai giống hệt nhau. ORM vẫn là `/Game/DVK/Test/T_Test_ORM`, nguồn vẫn là `models/moi-truong/textures/Test/T_Test_ORM.png`.

## Nhập lại: THỦ CÔNG

Lần hai được nhập lại bằng script (AssetImportTask, cùng đường dẫn). Auto Reimport chưa chạy được lần nào:

- Có cờ `-unattended`: không thể chạy. `UnrealEdEngine.cpp` chỉ tạo bộ Auto Reimport khi editor không ở chế độ này. Mọi script UE của dự án đang dùng cờ đó.
- Bỏ cờ `-unattended`: thử hai lượt, mỗi lượt ghi đè hai lần và chờ 28 giây mỗi lần, không có lần nhập lại nào. Bộ theo dõi có chạy nhưng tệp nhớ đệm cho thấy nó vẫn dùng cấu hình mặc định `/Game/`, chưa nhận `models/moi-truong/textures/Test` khai trong ini. Chưa rõ vì sao ini không được nhận.
- Chưa thử: khai thư mục trong Editor Preferences của editor có cửa sổ.

## Vấn đề còn lại

1. **Painter bị chặn.** Gỡ: chủ dự án tự lưu `Knight.spp`, hoặc cho phép bỏ thay đổi chưa lưu. Sau đó chạy `pipeline/a03/4_painter.py` lần lượt `tao`, `doi`, `tra`. Script này **chưa chạy thử**; nó tự dừng nếu project còn thay đổi chưa lưu. Sau mỗi lần xuất cần nhập lại và chụp lại hai ảnh.
2. **`models/moi-truong/fbx/Test/armor_upper_low.fbx` (có từ 16:49) sai cỡ.** Vào UE cả giáp thân trên chỉ rộng 14,3 cm, trong khi riêng tấm thân `giap_body` ở v004 đã rộng 32,5 cm. Có vẻ nhỏ hơn cỡ thật khoảng 10 lần. Không dùng làm mẫu tỷ lệ. Tôi giữ nguyên tệp và dùng `SM_Test_Giap.fbx`.
3. (Đã làm tiếp ở lần 03: phần Painter xong.) Cấu hình xuất và nhập được lưu dạng số liệu trong `preset.md` và JSON, không có ảnh chụp hộp thoại vì chạy không cửa sổ.

## Bước kế

A03 còn lại đúng phần Painter. A16 dùng được cấu hình FBX tĩnh đã đo ở đây. Đổi thông số xuất FBX hoặc bật Interchange FBX thì phải đo lại khối 1 m.
