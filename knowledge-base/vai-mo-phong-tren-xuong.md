---
name: vai-mo-phong-tren-xuong
description: Dùng khi váy, khăn, áo choàng, xích treo trên chuỗi xương và phải bay theo đòn đánh đã chốt, tính trước trong Blender rồi ghi thành key. Từ khóa - PBD, mô phỏng vải, vải xuyên chân, tay ăn vào khăn, váy cứng, váy giật, vải nhàu, dải lụa, quán tính, nối clip.
tools: Blender 5.2 chạy nền, numpy
---
# Mô phỏng váy và khăn trên chuỗi xương

Chưng cất từ dự án giáo ( 25-12-2026), script `anims/giao/script/t1_vai.py`, qua bốn bản (13 tới 16). Cách khác, dùng lò xo từng khớp và lưới thật cho clip của kiếm, nằm ở [ghep-animation.md](ghep-animation.md) mục 9 và 10.

## Dùng khi nào
- Nhân vật có xương váy và khăn sẵn, mỗi dải 4 tới 6 đốt. Game không chạy mô phỏng vải thời gian thực.
- Đòn đánh mạnh: lộn, nhảy, quỳ, xoay. Vải phải đi thành tấm chứ không phải từng dải rời.
- **Chỉ làm khi động tác thân đã chốt.** Đổi thân là phải chạy lại từ đầu và render lại.

## Tóm tắt
- **Nối các dải thành một tấm.** Mỗi dải bay riêng thì mép nhăn cụm và giật. Thêm ràng buộc ngang và chéo giữa hai dải kề.
- **Va chạm bằng đỉnh lưới vải thật**, không bằng điểm xương. Đo khoảng 1.500 đỉnh rồi dồn lực đẩy ngược về điểm chuỗi theo trọng số.
- **Giữ quan hệ trong và ngoài:** chân luôn ở mặt trong váy, khăn luôn ở mặt ngoài váy. Đẩy theo hướng gần nhất thì vải kẹt sai phía.
- **"Bay" là do hướng vải trễ dần từ gốc ra ngọn.** Giảm trọng lực hay thêm gió chỉ làm vải nhăn.
- **Số đo không thấy hết lỗi.** Phồng, nhăn, cắt xuyên phải nhìn ảnh có tô màu theo từng loại vải.

## Quy trình
1. **Đọc clip:** mỗi khung lấy ma trận xương cha, xương thân, tay, chân (`doc`).
2. **Dựng lưới điểm:** gốc chuỗi ghim cứng. Cạnh dọc giữ độ dài; cạnh cách một đốt chống gập; cạnh ngang và chéo nối thành tấm.
3. **Mô phỏng thô (PBD):** 12 bước con mỗi khung, 4 vòng lặp mỗi bước, có trọng lực và lực cản gió. Va chạm viên nang cho nhanh.
4. **Dẫn hướng dải lụa** (`dan`): mỗi đốt nhìn vận tốc của gốc ở thời điểm sớm hơn một chút, đốt càng xa gốc trễ càng nhiều, rồi nghiêng ngược hướng bay. Nới lực dẫn khi hông xoay gấp mà người đang thẳng.
5. **Thư giãn cả quỹ đạo** (`thu_gian`): làm mượt theo thời gian mạnh rồi giảm dần, sau mỗi vòng đẩy vải khỏi lưới thân. Hai đầu clip giữ nguyên.
6. **Đẩy bằng lưới thật** (`day_vai`): khúc chân, tay, thân được đổi thành bảng bán kính theo góc và chiều dài, đo từ lưới. Tra bảng nhanh hơn dò lưới mà vẫn đúng hình ủng, giáp.
7. **Giữ trong ngoài** (`ben`), rồi **bỏ gai** (`bo_gai`): khung nào lệch quá ngưỡng so với trung bình hai khung bên thì kéo về.
8. **Nối clip:** tính cả chuỗi một lần rồi mới cắt. Đoạn nối bắt đầu từ vị trí **và vận tốc** vải của chuỗi tại khung cắt; khung đầu cuối ép trùng.
9. **Ghi key** cho mọi action, kể cả đoạn nối. Thân, tay, vũ khí không được đổi: so lại để chắc.

Thời gian: khoảng 145 giây cho 265 khung chuỗi và 4 đoạn nối, một tiến trình, CPU.

## Tham số đáng chỉnh
| Muốn | Biến trong `t1_vai.py` | Ghi chú |
|---|---|---|
| Vải trễ nhiều hơn | `TRE` (2,2 khung mỗi đốt) | Quá cao thì khăn quất vào chân lúc đổi hướng |
| Bay xa thân hơn | `KAP` (0,4), `NHE` (0,55) | |
| Bớt cứng | `KDAN` (0,45) nhỏ lại | Nhỏ quá thì mất dáng dải lụa |
| Nới khi xoay gấp | `XOAY` (5), `XV` (1) | Thêm ở bản 15 |
| Mượt hơn | `MUOT` (2,8), `VONG` (4) | Mượt quá thì mất nhịp đòn |

Đổi thử qua biến môi trường `TSV`, `TSV2`, `TSV4`, không sửa script. `tmp/h7/ba.sh` chạy vài bộ tham số song song rồi ghép ảnh cạnh nhau. Đặt `OPENBLAS_NUM_THREADS=1` khi chạy song song.

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ |
|---|---|---|
| Va chạm bằng điểm xương và viên nang | Ủng chọc xuyên váy | Lưới vải to hơn chuỗi điểm; thay bằng đỉnh lưới |
| Mỗi dải một chuỗi riêng | Mép nhăn cụm, giật | Nối thành tấm |
| Giảm trọng lực, thêm gió cho "bay hơn" | Vải nhăn, không bay | Thay bằng dẫn hướng trễ dần |
| Không cho khăn bọc ống chân đang quỳ (`THAP=.30`) | Khăn bị cắt xuyên nặng hơn | Để 0 |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Váy đuôi dài gập ngang kỳ lạ | Dáng nghỉ của xương trải trên sàn | Duỗi thẳng đuôi trong dáng nghỉ của mô phỏng (`PT`) |
| Khăn chìm vào váy | Chỉ đẩy khỏi thân, không đẩy khỏi váy | Bước giữ trong ngoài |
| Vải hất một khung rồi về | Hai phép đẩy tranh nhau | `bo_gai` sau cùng, giữ khung đầu cuối |
| Chỗ nối đòn vải khựng | Chỉ khớp vị trí, không khớp vận tốc | Lấy cả vận tốc từ chuỗi |
| Bản không váy và có váy lệch nhau trên trang | Chỉ render lại một bộ | Đổi động tác thì render **cả hai** bộ |

## Cổng kiểm (số của bản 16)
Đo bằng `bash tmp/h7/do3.sh <tên blend trong tmp/h7>`. Đơn vị là số điểm hoặc mặt chạm trung bình mỗi khung, chỉ dùng để so hai bản với nhau.

| Phép thử | Bản 15 | Bản 16 | Ghi chú |
|---|---|---|---|
| Cả chuỗi: khăn trong chân | 6,6 | 9,0 | Tệ hơn, chấp nhận vì động tác thân đã đổi |
| Cả chuỗi: chân qua vải | 100 | 118 | |
| Cả chuỗi: tay qua khăn | 10,7 | 13,8 | Nặng nhất ở một nhịp lúc lộn |
| Nối đòn 1 về thủ thế: khăn trong chân | 85,7 | 43,7 | |
| Nối đòn 1 về thủ thế: chân qua vải | 815 | 472 | |

Không có ngưỡng tuyệt đối nào được chốt. Người dùng duyệt bằng mắt trên video.

## Chưa giải quyết
- Đổi hướng gấp trên không (lộn) vẫn còn khăn chạm tay và chân.
- Clip đi, chạy, né, nghỉ của giáo chưa chạy bước này; vào game thấy váy phất gắt lúc chạy.
- Tóc chưa mô phỏng.

## Nguồn
`anims/giao/script/t1_vai.py`; đo và ghép ảnh: `anims/giao/du-lieu/h7/{do2.sh,do3.sh,hat.py,dovai.py,noivai.py,sothan.py,gheptp.py}`, bộ thước trong `do2/`, `do3/`.
