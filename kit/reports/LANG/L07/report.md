# L07. Bãi chiến trường

## Đã làm
- Năm bản chi tiết cùng tên khối thô, trong `models/moi-truong/fbx/VillageProps/`: `SM_Lang_Thuyen` (6.488 tam giác), `Chong` (2.052), `RaoChan` (3.628), `Xe` (3.826), `CoTran` (1.276). UCX lấy thẳng từ công thức `l02_khoi_tho.py`.
- Khiên, khiên vỡ, giáp gỉ rỗng, cụm tên: `SM_LangDo_Khien`, `KhienVo`, `Giap`, `CumTen`. Kiếm, giáo dùng lại `fbx/Weapons`. Không có xác người.
- `models/moi-truong/bo-tri/de-xuat/placements_lang_tran.json`: đủ 110 vật của `bai_tran.json` (khiên 20, kiếm 18, giáo 18, giáp 14, tên 14, chông 10, rào 5, cờ 5, thuyền 3, xe 3); 21 vật có va chạm.

## Khi ghép
- **Bỏ 26 vật nhóm `tran` đang có trong `placements_lang.json`**, nếu không sẽ có hai bản chồng nhau.
- `fbx/Village` và `fbx/VillageProps` cùng có 5 tên trên. Phải nhập bản trong `VillageProps`.

## Kiểm (`l08_kiem.py -- tran`, số liệu ở `kiem.json`)
0 lỗi: không lơ lửng, không đè nhau, lòng đường 4 m trống, không vật nào cao quá 3 m trong khe nhìn biển.
- Kiếm, giáo, chông, cờ, tên, thuyền, rào có phần chôn dưới đất nên được miễn kiểm chìm.
- Tám lượt đẩy vật ra khỏi lòng đường: hai lượt cho thuyền (2,1 m và 0,5 m), còn lại 0,09–0,36 m. Vị trí mới nằm trong tệp đề xuất; `bai_tran.json` giữ nguyên.

## Khác khối thô, chưa đạt
- Hình nhô hơn khối thô: chông 0,24 m, rào 0,19 m, xe 0,31 m theo chiều cao, cờ lệch 0,26 m. Phần nhô không có va chạm.
- Chưa nhập Unreal, chưa đo tốc độ. Ảnh chưa có cỏ, cây, bùn; kiếm trong ảnh ngả hồng do vật liệu xem thử, không phải texture thật.

Ảnh: `anh/tran_1.jpg` (từ rào nhìn ra biển), `tran_2.jpg` (từ bãi nhìn vào), `tran_3.jpg` (mạn thuyền cháy).
