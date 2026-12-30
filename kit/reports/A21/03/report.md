# A21, lần 03: số đo cuối của U3 (cháy trắng ở đồng cỏ)

Không ghi PASS. Ảnh "chốt" chụp lúc 01:00–01:01 ngày 24-12-2026, trên map lưu 00:59:53. Map 01:04:16 chỉ khác ở chỗ 6 nhóm cây đặt bóng RIGID; chưa chụp lại trên map này.

## Thông số `vung_dong`

| Bản | auto_exposure_min_brightness (cd/m2) | highlight contrast | shadow contrast |
|---|---|---|---|
| Trước (tắt tác dụng) | 0 | 1 | 1 |
| 00:21 | 0,4 | 0,75 | 1 |
| Chốt | 0,18 | 0,6 | 0,7 |

## P14, máy quay 8 hướng, nhân vật đứng yên

Vùng nhân vật = chỗ khác khung không người, lọc nhiễu, có thể lẫn ít cỏ lay. "Trên 235" tính theo độ sáng; "trên 250" là có ít nhất một kênh màu vượt 250.

| Hướng | Trên 235: trước | 00:21 | chốt | Trên 250: trước | 00:21 | chốt |
|---|---|---|---|---|---|---|
| 0 | 0,66% | 0,17% | 0,13% | 0,16% | 0,12% | 0,08% |
| 45 | 0,44% | 0,12% | 0,09% | 0,09% | 0,04% | 0,03% |
| 90 | 0,28% | 0,06% | 0,06% | 0,06% | 0,03% | 0,02% |
| 135 | 0,75% | 0,18% | 0,25% | 0,26% | 0,05% | 0,10% |
| 180 | 5,07% | 0,01% | 0,63% | 1,41% | 0,00% | 0,00% |
| 225 | 5,35% | 0,12% | 0,51% | 1,88% | 0,07% | 0,06% |
| 270 | 2,77% | 0,26% | 0,25% | 0,34% | 0,17% | 0,21% |
| 315 | 0,30% | 0,12% | 0,07% | 0,09% | 0,04% | 0,03% |

Cao nhất ở bản chốt: 0,63% trên 235 (ngưỡng 1%). Cả ba kênh cùng trên 250: tối đa 0,007%.

## Điểm dưới 12/255, tính trên cả khung

| Góc | Trước | 00:21 | Chốt |
|---|---|---|---|
| P12 chiều đi | 7,5% | 18,6% | 0,7% |
| P13 chiều đi | 2,1% | 7,6% | 0,3% |
| P13 chiều về | 6,8% | 17,8% | 0,4% |
| P15 nhìn ra rừng | 0,0% | 0,1% | 0,0% |
| P14 hướng 135 | 0,0% | 12,8% | 0,0% |
| P14 hướng 180 | 0,0% | 15,2% | 0,0% |

Ở P15 số này gần 0 ở cả ba bản, nên không chứng minh được mức cải thiện; phải xem ảnh. Ở các góc còn lại, bản rải vũ khí và cỏ của ảnh chốt khác hai ảnh trước, nên chênh lệch có lẫn một phần nhỏ do cảnh.

## Bằng chứng

- `can_360.jpg`, `bang_360.jpg`: hàng trên trước, giữa 00:21, dưới chốt. `do.json`: số đo.
- `thu/bang.jpg`, `thu/do.json`: năm mức đã thử. Khung `thu/P14_135_m0.png` chụp khi cảnh chưa tải xong, không dùng.
- `../02/u3/`: ảnh trước và bản 00:21. `../../A19/04/`: P12, P13, P15 bản chốt.
- U7: `../../A18/03/re_roi_dung_len.png` chụp thường, cùng góc, không có mảng xám; mảng ca rô chỉ hiện khi bật ShowFlag.Collision.

## Chưa thử

- Ảnh và FPS trên map 01:04:16; bản đóng gói.
- Quay 360 độ liên tục lúc chơi: mới đo từng hướng, mỗi hướng chờ 3 giây cho phơi sáng ổn định.
- 8 hướng ở điểm khác ngoài P14.
