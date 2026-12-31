# Làng chợ cháy

Làng bị đốt nhiều năm trước, nằm quanh chân lâu đài, thêm vào map V2 ngày 31-12-2026. Có 21 công trình, bảy nơi vào được, bốn nơi lên cao ngắm cảnh, bãi chiến trường và cầu tàu ở phía đông.

| Cần | Xem |
|---|---|
| Kế hoạch, bản đồ, mô hình 3D | [ke_hoach_lang.html](ke_hoach_lang.html) |
| Tên, kích thước, vùng cấm mà mọi script phải theo | [HOP_DONG.md](HOP_DONG.md) |
| Ai làm phần nào | [PHAN_VIEC.md](PHAN_VIEC.md) |
| Đường đi từ điểm đầu tới làng | `pipeline/lang/tien_do/duong.html` |
| Báo cáo từng bước L01 đến L12 | `kit/reports/LANG/` |
| Bài học dùng lại được | mục "Bài học từ làng chợ cháy" trong [knowledge-base](../../knowledge-base/README.md) |

## Nguồn và cách dựng lại

- Bố cục: `pipeline/lang/bo_cuc.py`. Model và script `l02` đến `l13`: `models/moi-truong/script/`. Vị trí vật: `models/moi-truong/bo-tri/`.
- Mã C++: `DVKFauna` (động vật), `DVKMiniMap` (phím M), `DVKLangTest` (bài đi thử), `DVKAudio` (bước chân theo mặt sàn).

```bash
export MSYS_NO_PATHCONV=1
bash pipeline/ue_final/ue_canh.sh py nhieu_nhom DVK_NHOM=b1_texture,b2_vat_lieu,b3_luoi,b5_canh
bash pipeline/ue_final/ue_canh.sh py b6_kiem_sau          # chạy riêng
bash pipeline/ue_final/ue_canh.sh game lang kit/reports/LANG/<lần> 300 -DVKFast -DVKRun
python pipeline/lang/ban_do.py && bash pipeline/ue_final/ue_canh.sh py b14_ban_do   # khi đổi bố cục
```

## Kết quả

- Đi hết làng 1.288 m: kẹt 0, rơi 0, cả trong bản đóng gói. Tuyến cũ P01 đến P18 vẫn đạt.
- 1080p, RTX 3080: 83 FPS ở P06, 91 đến 96 FPS ở tám điểm còn lại. Làng tốn 0 đến 0,3 ms.

## Còn lại

- Cả game chậm thêm 2 đến 3 ms so với đầu đêm 31-12, không do làng, chưa rõ nguyên nhân.
- Cổng làng thiếu một bản lề; thanh gỗ trên cửa nhà gác cổng và lò bánh chồng nhẹ lên vòm đá.
- Nhà chưa có LOD. Quán rượu còn tối. Thuyền đứng sát hơi mờ.
- Chưa có ảnh gần của khiên vỡ, biển hiệu, yên ngựa và chuột trong Unreal.
