---
name: lua-tren-vu-khi
description: Dùng khi vẽ lửa bám theo nhát chém, aura lửa, lưỡi vũ khí bị nung, hoặc khi lửa trông giả; từ khóa - flipbook CC0, bộ đệm nhiệt, bào mòn, dải màu nhiệt, scene view extension sau Tonemap, custom stencil, shader UE 5.9.
---
# Lửa trên vũ khí

Nét chém, nhịp, mockup: [net-chem-va-mockup](../../chung/knowledge-base/net-chem-va-mockup.md). Tiếng: [tieng-lua](tieng-lua.md). Số của kiếm: [LUA_TREN_KIEM](../docs/LUA_TREN_KIEM.md).

## Tóm tắt

- **Lửa vẽ bằng nhiễu bị chê là giả.** Dùng ảnh mô phỏng lửa thật (flipbook CC0), ghi "nhiệt" vào bộ đệm chung rồi mới tô màu.
- **Vẽ sau Tonemap**, vì màu người dùng duyệt trên trang là màu màn hình.
- **Lửa tắt bằng bào mòn**, không bằng giảm độ sáng.
- **Lưỡi nóng trước khi chém, nguội sau khi chém.** Aura mỏng và đỏ hơn lưỡi.

## Cách vẽ

### 1. Vẽ lửa trên trang

1. **Nguồn:** `vfx/nguon/lua_cc0/` (Unity Labs Paris, CC0, xem `NGUON.txt`). Ghép thành atlas 8×8. Đang dùng FireBall04, FireBall02, Flame03-hollow, Flame02.
2. **Bộ đệm nhiệt:** mỗi ngọn lửa ghi nhiệt vào RGB bằng phép MAX, mật độ vào alpha bằng phép ADD. Chồng nhiều ngọn không bị cháy trắng.
3. Làm nét bằng cách trừ bản mờ (mip), rồi mới tô theo dải màu đo từ clip mẫu:

   | Độ sáng | 0,22 | 0,36 | 0,50 | 0,64 | 0,78 | 0,92 |
   |---|---|---|---|---|---|---|
   | RGB | .42 .12 .11 | .63 .22 .15 | .77 .37 .25 | .88 .56 .40 | .94 .76 .58 | .99 .94 .82 |

4. **Lửa tắt bằng bào mòn**, không bằng giảm độ sáng: mảng lửa thủng dần nhưng phần còn lại vẫn nóng.
5. Hai lớp trước và sau người. Độ sâu so với tâm người quyết định vào lớp nào; lớp sau bị mặt nạ người cắt. Trong UE thì depth test lo việc này.
6. Lửa hắt sáng lên người và mặt đất, lấy từ mip rất mờ của chính bộ đệm.

### 2. Lưỡi nung và aura

- **Nung:** khử màu thép, giữ độ sáng của ảnh gốc để còn thấy khối, cộng dải nhiệt nóng dần về mũi, thêm vảy oxit sẫm trôi chậm, và quầng sáng lấy từ mặt nạ lưỡi làm mờ.
- **Đường bao nhiệt** (khung 60 hình/giây, `t0` là lúc bắt đầu vệt): nóng lên từ t0−20 tới t0+3; nguội từ t0+30 tới t0+98. Đỉnh tăng dần theo lực của đòn, khoảng 0,7 tới 1,1.
- **Aura:** ngọn lửa đặt **dọc** lưỡi, chồng nhau, dạt ngược hướng vung cộng lực nổi, chỉ lấy phần vuông góc với lưỡi. Tắt sớm hơn nung: t0+16 tới t0+58.
- Aura phải mỏng và đỏ hơn lưỡi (nhiệt khoảng 0,8), nếu không lưỡi chìm trong lửa.
- Lửa sinh ở vị trí kiếm cũ thì bị bỏ lại khi vung nhanh. Kẹp độ trễ tối đa 8 cm.
- Lưỡi nhìn cạnh chỉ còn vài px, mặt nạ thủng: bù bằng một dải theo đường thẳng gốc đến mũi.
- Dải màu nung chỉnh cho lửa cam. Bảng màu khác (xanh, tím) phải dùng hệ số trung tính.

### 3. Bật lửa bằng phím: cháy dần từ mũi xuống

- Tham số `Burn` của shader gồm: độ nóng, vị trí mép cháy (1 ở mũi, 0 ở gốc lưỡi), độ sáng mép, thời gian chảy. Mép đi hết lưỡi trong số giây của `Spread`.
- **Chỉ nung phần lưỡi:** stencil gồm cả vũ khí, nên phải cắt theo hình chiếu lên đoạn gốc lưỡi đến mũi.
- Mức lúc đứng yên tách khỏi mức lúc chém (`IdleHeat`, `IdleAura`, `IdleRate` trong `FDVKFireLook`). Lúc đứng yên phải nhẹ hơn hẳn, nếu không nhát chém mất chỗ để bùng lên.
- Tiếng bật và tiếng chém: xem [tieng-lua](tieng-lua.md).

## Lửa kiểu 7 trong game

**Cách làm: chuyển nguyên bộ vẽ của trang sang game**, không dựng lại bằng vật liệu hay Niagara. Nhờ vậy hình ra giống bản người dùng đã duyệt.

1. **Lượt vẽ riêng sau Tonemap** (module `DVKFire`, lớp `FDVKFireView` kế thừa `FWorldSceneViewExtension`): bộ đệm nhiệt (MAX ở R, cộng dồn ở A), mặt nạ lưỡi kiếm, rồi một lượt ghép màu. Vẽ sau Tonemap vì màu của trang là màu màn hình; vẽ trước thì tonemap và bloom đổi màu.
2. **Module phải nạp ở `PostConfigInit`**, nếu không shader toàn cục đăng ký quá muộn.
3. **Mô phỏng hạt** (`DVKFireSim`): cùng hàm ngẫu nhiên, cùng hằng số với `index.html`, tính trên luồng game bằng camera của chính khung đó. Tọa độ là "điểm ảnh ảo" cao 720.
4. **Người che lửa:** custom depth, stencil 1 cho người, 2 cho kiếm (`r.CustomDepth=3`). Lửa ở sau tâm người bị thân che; cảnh vật chỉ che khi đứng trước lửa hơn khoảng 130 đến 220 cm.
5. **Không làm tối cảnh:** nền tối của trang chỉ để xem mockup. Muốn so ảnh với trang thì đặt `dvk.Lua.ToiNen 1`.
6. **Kiếm nóng trước khi chém:** tính số giây còn lại tới lúc quét theo nhịp đòn (`ToFrame` trong `DVKHeavyFX.cpp`), không đoán bằng hằng số.
7. **Kiểm:** chụp cùng khung với trang, xếp hai bảng ảnh cạnh nhau (`Luu_tu_nhap/bang_g7.py`), rồi mới chụp trên đảo.

Phím mở console đang tắt (`ConsoleKeys=None` trong `Config/DefaultInput.ini`), nên chỉnh thử bằng tham số lúc mở game. Danh sách biến: [fire/docs](../docs/README.md).

**Chi phí đo 25-12-2026** (rừng, mốc 5, 1280×720, RTX 3080, hai lượt có và hai lượt không lửa, trung vị lúc chém): cả khung 21,4–21,6 ms khi có lửa, 19,3–19,4 ms khi không; tức thêm khoảng 2 ms, gần hết ở GPU. Đứng yên không đáng kể. Bộ đệm nhiệt cố định cao 720 nên không tăng theo độ phân giải; lượt ghép màu thì có. Lúc đo, chương trình khác giữ gần 6/10 GB VRAM nên số tuyệt đối xấu hơn máy trống; ở 1920×1080 khi đó cả hai bản đều tụt còn 15–21 hình/giây, không dùng để so được. Đo lại bằng `Luu_tu_nhap/do7.sh` và `Luu_tu_nhap/doc_do7.py`.

**Bẫy khi đo:** xem VRAM đang bị chiếm bao nhiêu trước. TSR ở 1080p lên 14–20 ms là dấu hiệu tràn VRAM, không phải lỗi hiệu ứng.

Bẫy đã gặp khi viết shader cho UE 5.9:

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Biên dịch shader dừng ở `WasInRootParameters` | Khai nhiều tham số trên một dòng (`Texture2D A, B;`) | Mỗi tham số một dòng |
| Game sập, `Failed to create pipeline state ... 80070057` ở lượt toàn khung | Pixel shader chỉ nhận `SV_POSITION`, lệch thứ tự với `FScreenVS` | Nhận `TEXCOORD0` trước `SV_POSITION` |
| Lửa thành các tấm chữ nhật | `SV_VertexID` không cộng đỉnh bắt đầu của `DrawPrimitive` | Truyền `First` bằng tham số, vẽ từ 0 |
| `static_assert` kích thước đỉnh sai | `FVector4f` canh 16 byte | Đặt các `FVector4f` lên đầu cấu trúc |
| Cả màn hình ám đỏ khi chỉ rung mà không có ngọn lửa | Bộ đệm nhiệt đã xóa mip 0 nhưng chưa sinh các mip nhỏ, chúng còn rác | Luôn sinh mip, kể cả khi không có hạt nào |
| Chuôi và tay đỏ theo lưỡi | Mặt nạ stencil gồm cả thanh kiếm | Cắt mặt nạ theo hình chiếu lên đoạn gốc đến mũi |

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Lửa bằng nhiễu trong vật liệu | Chủ dự án chê "quá fake" | Thay bằng flipbook mô phỏng | Lửa vẽ tay kiểu anime |
| Cộng màu trực tiếp từng ngọn | Cháy trắng ở chỗ chồng **(suy ra)** | Đổi sang bộ đệm nhiệt | Tia lửa nhỏ, thưa |
| Aura đặt vuông góc lưỡi | Trông như lông chim | Đặt dọc lưỡi | Không |

## Chưa giải quyết

- Màu lửa nằm trong `Shaders/DVKFire.usf`, chưa đổi được theo từng vũ khí.
- Lưỡi to bản như rìu: phần đỏ tính theo đoạn thẳng gốc tới mũi, có thể không đều **(chưa kiểm)**.
- Bản đóng gói từng văng vì lỗi card đồ họa, chưa rõ nguyên nhân: [ue-dong-goi](../../../knowledge-base/ue-dong-goi.md).
