# Hợp đồng bố cục làng

Chủ dự án chốt ngày 31-12-2026. Bảng sinh từ `pipeline/lang/bo_cuc.py`; đổi vị trí thì sửa ở đó rồi chạy `python pipeline/lang/bo_cuc.py ghi` và `python pipeline/lang/hop_dong.py`. Kế hoạch có hình: [ke_hoach_lang.html](ke_hoach_lang.html).

## Đã chốt

- Làng cháy **đã nhiều năm**: than nguội, rêu, cỏ mọc lại. Không khói, không tàn lửa đỏ.
- **Vào tầng trệt 7 nơi, lên cao ngắm cảnh ở 4 nơi.** Nhà dân, lò bánh, tiệm thảo dược, nhà gác cổng chỉ nhìn vào.
- **Cầu tàu làm luôn đợt này**, đi được tới đầu cầu. Tường biển vô hình dời ra quanh cầu.
- Hiệp hội, lò rèn, nhà nguyện ở khu riêng. Giếng ở góc rừng cạnh quán rượu, không nằm trên đường.
- Đồ vật khoảng 300 món. Không có chó hoang.
- Chỉ mượn nguyên tắc thiết kế từ ELDEN RING, Dark Souls, The Witcher 3; không chép công trình, hoa văn hay tài nguyên.

Hai mục trên mở rộng đề bài gốc (`kit/AGENTS.md` ghi không làm nội thất). Đây là quyết định của chủ dự án, chỉ áp dụng cho làng.

## Lô nhà

Tọa độ Unreal, cm. X về bắc, Y về đông. Sàn đã gồm 15 cm móng trên điểm đất cao nhất.

| Mã | Công trình | Khu | X | Y | Sàn Z | Rộng × sâu (m) | Cao trước cháy (m) | Vào |
|---|---|---|---|---|---|---|---|---|
| `hiephoi` | Hiệp hội thương nhân | hội | 8463 | 2587 | 927 | 18 × 12 | 16,5 | tầng trệt và lên cao |
| `nguyen` | Nhà nguyện | hội | 8499 | -148 | 931 | 9 × 14 | 13 | tầng trệt |
| `loren` | Lò rèn | hội | 6395 | 2455 | 975 | 12 × 9 | 9 | tầng trệt |
| `quanruou` | Quán rượu Mỏ Neo Gãy | phố | -1794 | 8819 | 914 | 14 × 10 | 12 | tầng trệt và lên cao |
| `kho` | Kho hàng | phố | 78 | 8950 | 936 | 16 × 10 | 9 | tầng trệt |
| `nha1` | Nhà dân 1 | phố | 1689 | 8687 | 913 | 8 × 7 | 7 | chỉ nhìn vào |
| `nha2` | Nhà dân 2 | phố | 2954 | 8342 | 929 | 8 × 7 | 5 | chỉ nhìn vào |
| `quanan` | Quán ăn, nhà trọ | phố | -3310 | 6225 | 972 | 13 × 9 | 9,5 | tầng trệt và lên cao |
| `lobanh` | Lò bánh | phố | -1943 | 6777 | 953 | 9 × 8 | 8 | chỉ nhìn vào |
| `duoc` | Tiệm thảo dược | phố | -798 | 7005 | 950 | 8 × 8 | 8,5 | chỉ nhìn vào |
| `nha3` | Nhà dân 3 | phố | 369 | 7040 | 943 | 8 × 7 | 7 | chỉ nhìn vào |
| `nha4` | Nhà dân 4 | phố | 1526 | 6883 | 961 | 8 × 7 | 5 | chỉ nhìn vào |
| `chuong` | Chuồng ngựa | phố | 2924 | 6415 | 968 | 12 × 7 | 5 | tầng trệt |
| `gaccong` | Nhà gác cổng | phố | -4638 | 5243 | 965 | 8 × 7 | 7 | chỉ nhìn vào |
| `thapcanh` | Tháp canh gỗ | phố | 5821 | 6465 | 919 | 5 × 5 | 11 | lên sàn chòi |

## Đường và cầu tàu

| Đoạn | Dài | Rộng | Dốc nhất |
|---|---|---|---|
| Phố V01 đến V10 | 215 m | 5 m | 6,3 độ |
| Đường bến D02 đến gốc cầu | 178 m | 4 m | 9,4 độ |
| Cầu tàu | 32 m | 3,2 m | mặt cầu cao 1,2 m trên biển |

Mốc đi thử: `kit/reference/route_lang.csv` (V phố, G lối giếng, D đường bến, T cầu tàu).

## Điểm ngắm

| Nơi | Mắt đứng (X, Y, Z) | Nhìn tới |
|---|---|---|
| `quanan` | -3498, 6578, 1282 | -4600, 7200, 950 |
| `quanruou` | -1536, 8300, 1234 | -4400, 6600, 950 |
| `hiephoi` | 8217, 2094, 1267 | 4000, 800, 1300 |
| `thapcanh` | 5741, 6376, 1759 | 0, 7800, 900 |

## Vùng cấm đặt vật

| Vùng | Giới hạn |
|---|---|
| Khe nhìn từ P14 ra biển | góc 75 độ, nửa rộng 7 m + 4,5% khoảng cách. Không vật nào cao quá 3 m |
| Lòng phố, lòng đường bến | rộng 5 m và 4 m, không vật có va chạm |
| Cửa, lối trong nhà, cầu thang | rộng tối thiểu 1,6 m, trần 3 m; cầu thang tháp canh 1 m. Dốc dưới 40 độ |
| Tuyến cũ P01 đến P18 | nhà cách tối thiểu 10 m |
| 9 mảnh địa hình `SM_IslandTerrain_*` | không sửa |

## Kết quả kiểm

- Đất dưới nhà chênh nhiều nhất 0,59 m. Cây gần nhất cách nhà 1,9 m. Nhà gần tuyến cũ nhất cách 20,4 m.
- Hai nhà sát nhau nhất: `lobanh` và `duoc`, cách 2,5 m.
- Cỏ phải bỏ: 2761 trên 27779 cụm.
- Vi phạm: không có.
