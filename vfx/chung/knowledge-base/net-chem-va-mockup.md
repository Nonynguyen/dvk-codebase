---
name: net-chem-va-mockup
description: Dùng khi làm hiệu ứng đòn cận chiến cho bất kỳ vũ khí hay nguyên tố nào - đọc video mẫu, làm trang mockup cho người dùng chọn, đường lưỡi từ clip, nhịp nén và khựng, dáng đòn quét, xoay, đâm; từ khóa - slash VFX, sword trail, hit stop, WebGL mockup, matte, MovieFrame lệch một khung.
---
# Nét chém, nhịp đòn và cách làm mockup

Phần chung, không thuộc nguyên tố nào. Lửa: [lua-tren-vu-khi](../../fire/knowledge-base/lua-tren-vu-khi.md). Làm clip: [ghep-animation](../../../knowledge-base/ghep-animation.md).
Đường dẫn trong mã tính từ ``. `<MK>` là `kit/reports/FX_HEAVY/mockup_lua`.

## Tóm tắt

- **Mockup trước, viết vào game sau.** Trang HTML vẽ hiệu ứng bằng WebGL lên ảnh chụp thật từ game. Người dùng kéo thanh, bấm "Chép lựa chọn", gửi lại một dòng tham số.
- **Đường lưỡi đọc từ xương trong clip**, không ghi vị trí mỗi khung lúc chơi. Nét chém nhờ vậy mượt và giống nhau ở mọi FPS.
- **Hình phải theo dáng đòn**: quét, xoay, đâm là ba hình khác nhau, dựng trong 3D rồi mới chiếu.
- **Lực đến từ nhịp trước, hình sau**: nén, vọt, khựng, rồi mới tới hiệu ứng và rung.
- **Ảnh MovieFrame N là khung game N−1.** Quên bù thì hiệu ứng lệch vũ khí tới khoảng 300 px lúc vung nhanh.

## Quy trình

### 1. Đọc video mẫu

1. Tách khung bằng ffmpeg, ghép thành tấm, ghi bảng: lớp nào, hiện ở khung nào, dài bao lâu, màu gì. Mẫu bảng: `pipeline/PLAN_HEAVY_FX.md`.
2. Kiểm video có tiếng không trước khi hứa làm tiếng theo mẫu. Video mẫu ở đây đo −91 dB, tức là câm.
3. Video quay lại màn hình có khung lặp, nên số khung chỉ gần đúng.
4. Đo màu từ khung hình, đừng đoán. Ví dụ: bảng màu lửa ở [lua-tren-vu-khi](../../fire/knowledge-base/lua-tren-vu-khi.md), mục 1.

### 2. Bản nháp trong game

Lúc làm nháp thì để sau cờ `-DVKHeavyFX`. Từ 25-12-2026 hiệu ứng của chuỗi thường bật sẵn, tắt bằng `-DVKKhongFX`; chém mạnh vẫn cần `-DVKHeavyFX` vì chưa được duyệt. Mã: `DVKHeavyFX.cpp`.

1. Mỗi đòn một dòng trong hồ sơ vũ khí (`DVKWeaponFX_<tên>.cpp`): clip, khung bắt đầu vệt, khung bắt đầu cắt, đỉnh, hết, lực, khựng, cao độ tiếng, có phải đòn kết không, nhịp, dáng lửa.
2. `FDVKBladePath::Read` đọc xương gắn vũ khí trong clip, tính 16 mẫu giữa hai khung bằng nội suy cong, làm mượt 3 lượt, cắt phần đầu chậm dưới 22% và phần cuối chậm dưới 12% tốc độ lớn nhất.
3. Vẽ sau khi tư thế của khung đã tính xong: gắn vào `FWorldDelegates::OnWorldPostActorTick`. Vẽ trong Tick thì vệt dùng tư thế khung trước.
4. Không vẽ vệt đi trước lưỡi kiếm.
5. Nhịp: đổi tốc độ montage theo khung (`FDVKBeat` trong hồ sơ). Lúc khựng tốc độ còn 0,04.
6. Clip không có root motion thì **nhân cùng hệ số vào tốc độ capsule** (`HeavyFX->Rate`), nếu không chân trượt lúc khựng. Không dùng global time dilation: phím quay chậm đang dùng nó.

### 3. Chụp nền cho mockup

Ba lượt quay cùng một chuỗi đòn, 60 hình/giây, dựng ngoài tuyến nên trùng nhau từng khung:

| Lượt | Cờ thêm | Lấy gì |
|---|---|---|
| Nền | `-DVKLight -DVKFXPlate` | Hình không hiệu ứng, và log `FXCAM` (máy quay, gốc và mũi lưỡi, tâm người), `FXW` (đường kiếm 3D), `FXPLATE` (đường kiếm trên màn hình) |
| Không người | thêm `-DVKFXMatte` | Ẩn người, giữ bóng. Hiệu của hai lượt là mặt nạ người |
| Lưỡi kiếm | `-DVKLight -DVKFXPlate -DVKFXKiem` | Lưỡi phủ xanh lá, tắt bloom. Mặt nạ = xanh lá trừ kênh lớn hơn trong hai kênh kia |

Lệnh mẫu: `Luu_tu_nhap/luc_chup.sh`. Đóng gói thành trang: `<MK>/dong_goi2.py`. Chỉ đổi đường lửa thì thêm `nhanh`, không phải nén lại ảnh.
**Kiểm phép chiếu:** script in độ lệch lớn nhất so với tọa độ do UE tính. Đã đo 0,25 đến 0,46 px.

### 4. Hình theo dáng đòn

Ba dáng có sẵn trong `EDVKStrikeShape` (`DVKFXCore/DVKElementFX.h`). Dựng trong không gian 3D rồi mới chiếu.

| Dáng | Hợp với | Cách dựng | Số cần chọn |
|---|---|---|---|
| `Path` | chém, quét, bổ | bám đúng đường mũi vũ khí đọc từ clip | không |
| `Ring` | xoay người | vòng nghiêng quanh người, trước cao sau thấp, tự khép trong ba khung cuối | bán kính, góc quét, cao, nghiêng, dày |
| `Lance` | đâm | ngọn thẳng phóng theo lưỡi lúc đâm hết cỡ | lùi, dài, nửa bề rộng |

Đòn xoay mà dùng `Path` thì hiệu ứng không bao quanh người. Đòn đâm mà dùng `Path` thì không ra cú đâm.

### 5. Co giãn thời gian ngay trên trang

Nén và khựng là phép ánh xạ khung ra → khung nguồn, nên thử được mà không quay lại. Lửa, máy quay và ảnh cùng đi qua một ánh xạ.
Độ lao người thì **không** giả được bằng co giãn: phải dựng clip khác và chụp lại. Mỗi mức một bộ ảnh, chỉ đóng gói từ khung 505 trở đi, tải khi được chọn.

Bảng mức lực của kiếm: [VU_KHI_KIEM](../docs/VU_KHI_KIEM.md).

## Công thức dùng lại

**1. Đọc đường lưỡi từ clip:** `DVKFXCore/DVKBladePath.cpp`. Gọi một hàm, không phụ thuộc nhân vật:
```cpp
const FDVKBladePath P = FDVKBladePath::Read(Clip, TEXT("Sword_R"), GocLuoi, MuiLuoi, KhungDau, KhungCuoi); // hai điểm trong hệ của xương
const float U = P.At(Khung); // 0..1 dọc nhát chém
```

**2. Nhịp đòn: nén, vọt, ghim:** `FDVKBeat` trong `DaoVongKiem/DVKWeaponFX.h`. Đòn quét thường nén 0,74 rồi vọt 1,45; đòn đâm nén 0,43 rồi vọt 1,75 và ghim lâu hơn.

**3. Chiếu điểm UE lên màn hình 1280×720** (`<MK>/dong_goi2.py`; `ma` nhận pitch, yaw, roll)
```python
def ma(rot):
    p,y,r=np.radians(rot); cp,sp,cy,sy,cr,sr=math.cos(p),math.sin(p),math.cos(y),math.sin(y),math.cos(r),math.sin(r)
    return np.array([[cp*cy,cp*sy,sp],[sr*sp*cy-cr*sy,sr*sp*sy+cr*cy,-sr*cp],[-(cr*sp*cy+sr*sy),cy*sr-cr*sp*sy,cr*cp]])
def chieu(P,c):  # -> x, y, sâu, xa
    q=c['M']@(P-c['O']); z=max(q[0],40.); f=640/math.tan(math.radians(c['fov'])/2); return 640+f*q[1]/z,360-f*q[2]/z,q[0],float(np.linalg.norm(P-c['O']))
```

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Niagara dựng bằng script | Chưa thử, chuyển sang lưới động C++ | Không chắc tạo được trọn hệ Niagara bằng Python | Khi có người mở editor |
| Vệt trắng đặt cứng chéo ngang | Sai hướng kiếm | Lấy hướng từ đường mũi kiếm thật | Không |
| Ghi vị trí kiếm mỗi khung rồi nối | Gãy khúc: ở 60 FPS mũi kiếm đi khoảng 65 cm mỗi khung | Thay bằng `FDVKBladePath` | Vật không có clip, ví dụ vật lý |
| Đòn 2 theo đúng đường kiếm | Lửa không bao quanh người | Thay bằng vòng 3D | |
| Đòn 4 theo đường quét | Không ra cú đâm | Thay bằng ngọn giáo thẳng | |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Lửa lệch lưỡi, đứng yên thì khớp | Ảnh MovieFrame N là khung game N−1 | Khung log `f` dùng ảnh `f+1`. Sau khi sửa: trung bình 0,8 px, lớn nhất 2,0 đến 2,4 px |
| Cú chém đầu không có hình | Vật liệu chưa biên dịch, khung bao rỗng | Vẽ trước tam giác diện tích 0 bằng mọi vật liệu, nới khung bao ×6 |
| Trang chớp đen khi đổi mức, console báo "attempt to use a deleted object" | Xóa texture cũ trước khi bộ mới sẵn | Tải xong, đổi con trỏ, rồi mới xóa; nối các lần tải thành hàng |
| Hai góc nhìn bị tráo | Thư mục đặt ngược: `ben` là yaw 0, `sau` là yaw 90 | `TEN` trong `dong_goi2.py` đã tráo lại; đừng sửa một phía |
| Ảnh kiểm không đổi sau khi sửa | Chrome headless hết giờ, còn ảnh cũ | Xóa tệp ra trước khi chụp; nhiều khung trong một lần tải (`anh.sh`) |
| Trang chạy 67–90 ms mỗi khung | Nhiều trang mockup mở cùng lúc | Chỉ mở một; khi đó 4,4 đến 4,7 ms |
| Máy gần hết RAM | Trang mang hơn 50 MB ảnh và nhiều bộ texture | Tải theo góc đang xem, đóng trang cũ |
| Script chụp trang hỏng ở phiên khác | `anh.sh`, `chup.sh`, `so.sh` ghi vào thư mục tạm của phiên cũ | Sửa biến `S` ở đầu script |
| Đổi mức lực mà quãng tiến không đổi | Bước chân tăng nhưng quãng capsule ghi cứng | Quãng tiến phải tính từ cùng hệ số, xem [ghep-animation](../../../knowledge-base/ghep-animation.md) |

## Cổng kiểm

| Phép thử | Ngưỡng (đề xuất, đặt sau khi đo) | Đã đo | Bẫy của chính phép đo |
|---|---|---|---|
| Phép chiếu so với UE | dưới 1 px | 0,25 đến 0,46 px | Chỉ đo một khung mỗi góc |
| Lưỡi trong ảnh khớp lưỡi tính ra | trung bình dưới 1,5 px | 0,8 px | Đo ở lúc vung nhanh; đứng yên luôn khớp |
| Thêm tính năng không đổi bản mặc định | gần 0 | chênh tối đa 2/255 | Phải cùng thời điểm, cùng tham số |
| Người chấm độc lập so với clip mẫu | tăng qua mỗi vòng | 6/10 rồi 7,5/10 | Đưa clip mẫu và ảnh, đừng đưa điểm mong muốn |
| Bấm dồn các nút trong Chrome thật | 0 lỗi console | 0 | Headless không thay được mắt xem chuyển động |
| Chuỗi đòn khi bật hiệu ứng | nối 1-2-3-4 | đúng khi đứng và khi chạy |  |
| So hai bản code sau khi sửa lõi | số đỉnh, nhịp, tiếng lệch 0 | hai lượt cùng code: 0 / 0 / 0, ảnh lệch trung bình 0,49/255 | Đừng đòi trùng mã băm: máy quay lệch cỡ 0,1 px và tệp tiếng là ngẫu nhiên. Đo độ lệch của hai lượt cùng code trước. Một lượt đơn lẻ có thể lệch tới 2,6 px ở 8 khung lúc lướt; khi nghi thì quay lại cả bản cũ |

## Chưa giải quyết

- Chém mạnh vẫn dùng hiệu ứng đời đầu.
- Đòn bị ngắt giữa chừng bằng lướt: hình lửa **(chưa kiểm)**.
- Quy trình thêm vũ khí thứ hai chưa chạy thử lần nào.
