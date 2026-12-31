# Lâu đài đổ nát

Lâu đài của một lãnh chúa Anh thời Viking (1016 đến 1042), nằm trong tường thành cũ, thêm vào map V2 từ ngày 31-12-2026. Có năm tầng, sân thượng, 19 phòng và hai tháp cầu thang. Cửa chính mở thẳng vào phòng ngai, nhà vua chết trên ngai gỗ. Bản đóng gói thử: `Build/dvk_laudai_0101d_deve` (Development).

| Cần | Xem |
|---|---|
| Kế hoạch có hình | [ke_hoach_lau_dai.html](ke_hoach_lau_dai.html) |
| Sáu lựa chọn đã chốt, hệ tọa độ, giới hạn | [HOP_DONG.md](HOP_DONG.md) |
| Tiến độ từng bước D01 đến D12 | `python pipeline/lau-dai/tien_do.py chay`, mở http://127.0.0.1:4048/ |
| Ảnh và số đo | `kit/reports/LAU_DAI/` |

## Tệp nằm ở đâu

| Phần | Tệp |
|---|---|
| Bố cục: phòng, tường, cửa, thang, chỗ thủng, đường đi thử | `pipeline/lau-dai/bo_cuc.py`, nguồn duy nhất |
| Khối thô, va chạm | `models/moi-truong/script/d02_khoi_tho.py` |
| Ảnh và vật liệu | `d03_tex.py`, `d03_vat_lieu_ue.py` |
| Tường, sàn, mái, thang, ngai | `d04_tuong.py`, `d04_ghep.py`, `d04_vo.py` |
| Nhà vua, xác lính, xác treo | `d06_nguoi.py` (cần MPFB trong Blender), lưới gốc và ảnh từ `d14_*.py` |
| Đồ vật vẽ bằng Substance Painter | `d13_*.py`, cách dùng ở đầu `d13_bo.py` |
| Dự án Painter | `models/moi-truong/painter/LauDai_*.spp` |
| Thảm, cờ, đống đổ, vũ khí, dụng cụ | `d08_sanh.py` |
| Máy công thành, ngựa, thang | `d09_may.py` |
| Đèn, phơi sáng trong nhà | `d11_anh_sang_ue.py` |
| Rải đồ trong sảnh và ngoài sân | `pipeline/lau-dai/rai_sanh.py` |
| Xếp đồ 17 phòng, xác trong nhà, danh sách đèn | `pipeline/lau-dai/bay_phong.py` |
| Gom vị trí cho Unreal | `pipeline/lau-dai/bay.py` |

Các script `d..` nằm trong `models/moi-truong/script/`. FBX ở `models/moi-truong/fbx/`: `LauDaiTho`, `LauDai`, `LauDaiDo`, `TuSi`, `LauDaiHero`; trùng tên thì thư mục sau đè thư mục trước. Vị trí vật ở `models/moi-truong/bo-tri/laudai/`.

## Dựng lại

`<python>` là Python có numpy và scipy. Đổi phần nào chỉ cần chạy lại từ phần đó.

```bash
. moi_truong.sh; export PYTHONUTF8=1
"$DVK_BLENDER" -b --factory-startup --python-exit-code 1 -P models/moi-truong/script/d08_sanh.py   # ví dụ; các script d khác tương tự
<python> pipeline/lau-dai/rai_sanh.py && <python> pipeline/lau-dai/bay_phong.py
python pipeline/lau-dai/bay.py                      # luôn chạy sau khi đổi vị trí hoặc chạy d02
<python> pipeline/lau-dai/kiem.py                   # trước khi mở Unreal
bash pipeline/lau-dai/chay.sh nhap                  # nhập và dựng map
```

## Thử

| Bài | Lệnh | Kết quả |
|---|---|---|
| Vị trí mọi vật, không cần Unreal | `<python> pipeline/lau-dai/kiem.py so` | Không còn lỗi nặng; 4 lỗi nhẹ, xem `kit/reports/LAU_DAI/D12/kiem.json` |
| Đi hết năm tầng, khối thô | `bash pipeline/lau-dai/chay.sh di <thư mục>` | Đạt: 207 mốc, 700 m, kẹt 0, rơi 0 |
| Đi hết năm tầng, bản cuối | như trên; mưa bão thêm `THEM_DI="-DVKThoiTiet=bao"` | Đạt: 701 m, kẹt 0, rơi 0. Trời bão: đạt, chạy trước khi có ảnh Painter |
| Tốc độ khung, bản đủ chi tiết (dưới 14,5 ms) | `python pipeline/lau-dai/chup.py <tên> <thư mục> do`, rồi `chay.sh chup <tên>` | Đạt: trung bình 8,0 đến 8,9 ms, p95 cao nhất 10,4 ms |
| Bản đóng gói | [02_QUY_TRINH.md](../02_QUY_TRINH.md), kết quả ở `kit/reports/LAU_DAI/D12` | Đạt: đi 701 m, kẹt 0, rơi 0; phép chạy hết kịch bản; P06 77, P14 82 hình/giây sau khi tắt Lumen async để hết văng. Riêng bài camera lúc chém mạnh không đạt, bản đóng gói trước lâu đài cũng vậy |

`kiem.py` báo vật lơ lửng hoặc chìm, xuyên tường, chắn cửa, nằm trên lỗ sàn, chắn lối đi, xuyên nhau, quay sai hướng và xác treo lệch cành. Lần đầu nó đọc FBX bằng Blender rồi nhớ lại; tệp nào đổi mới đọc lại.

## Cần nhớ

- Python trong Unreal không có numpy, nên script `_ue.py` không được import `bo_cuc.py`. Tính sẵn ra JSON rồi đọc.
- Blender và Unreal ngược dấu trục Y của lưới. Lấy kích thước từ Blender thì đổi dấu Y trước khi dùng.
- Mọi lưới vỏ chung một gốc, không xoay.
- Lưới trong `LauDaiHero` chỉ được dùng khi mọi bộ ảnh của nó đã có; danh sách ở `bo.json`, ghi bằng `d13_ghi_bo.py`.
- Nhà vua: luôn nhập lưới và ảnh cùng lúc, vì UV đi kèm nhau.
- Xuất lại ảnh nhân vật từ Painter thì phải chạy tiếp `d14_mat_na.py <bộ> sau`, nếu không tóc và lông bị nhiễu.
- Đo tốc độ khi không có Blender, Painter nào chạy; máy bận làm lệch tới 4 ms.

## Còn lại

- Chủ dự án đã duyệt ảnh cận cảnh nhà vua. Bóng dáng, cỡ phòng (D02) chưa có lời duyệt riêng.
- Camera hơi giật lúc chém mạnh (`kiem_may_quay.py`), có từ trước lâu đài.
- Chưa ai nghe thử tiếng lửa và ruồi trong lâu đài; mới kiểm bằng số.
