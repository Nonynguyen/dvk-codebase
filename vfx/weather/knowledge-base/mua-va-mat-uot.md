---
name: mua-va-mat-uot
description: Dùng khi thêm mưa, bão, sương, mặt ướt, vũng nước hay sét vào một map UE có sẵn mà không sửa map và vật liệu; khi mưa trông như dính vào màn hình, quanh nhân vật có vành trong suốt, trong nhà vẫn mưa, rừng mưa quá tối.
---
# Mưa, mặt ướt và sét phủ lên map có sẵn

UE 5.9, tháng 12-2026. Mã: `game/DaoVongKiem/Source/DVKWeather/`, `game/DaoVongKiem/Shaders/DVKWeather.usf`, `game/DaoVongKiem/Source/DaoVongKiem/DVKWeather.cpp`. Cách dùng và số đo: [docs/README](../docs/README.md). Làm mockup cho người dùng chọn: [net-chem-va-mockup](../../chung/knowledge-base/net-chem-va-mockup.md).

## Tóm tắt

- **Không sửa map, không sửa vật liệu.** Một `FWorldSceneViewExtension` làm ướt GBuffer sau base pass, rồi vẽ hạt mưa sau Tonemap. Tắt đi là về đúng cảnh gốc.
- **Mọi thứ của mưa phải neo vào thế giới**, không neo vào điểm ảnh. Sai chỗ này là người chơi nói ngay "mưa dính vào màn hình".
- **Giọt chạm đất quan trọng hơn vệt rơi.** Có vệt mà không có tia bắn và vòng nước thì mắt không tin là mưa rơi xuống đất.
- **Thử ở đúng chỗ người chơi đứng và đúng bản họ mở.** Ảnh ở cổng thành đẹp không nói gì về rừng dưới tán cây.

## Quy trình

1. Mockup HTML trên ảnh chụp thật từ game, cho người dùng duyệt từng kiểu thời tiết.
2. Module riêng, `LoadingPhase` là `PostConfigInit`, vì shader toàn cục phải đăng ký trước khi engine khởi động xong.
3. `UTickableWorldSubsystem` giữ trạng thái: lần đổi đầu tiên ghi lại giá trị gốc (nắng, trời, sương, vật liệu gió, cvar), về "Hiện tại" thì trả lại.
4. Làm ướt trong `PostRenderBasePassDeferred_RenderThread`: tối màu nền, giảm roughness, thêm vũng ở chỗ phẳng.
5. Ảnh độ sâu trực giao chụp từ trên xuống (rộng 140 m, 1024², chụp lại sau mỗi 25 m di chuyển) cho biết chỗ nào có mái che.
6. Vệt mưa và giọt bắn vẽ sau Tonemap, bỏ từng điểm ảnh bị vật khác che.
7. Kiểm bằng `vfx/weather/script/thu_game.sh`, `thu_phim.sh`, và `thu_phim.sh thu_dong` (chạy, xoay camera).

### Đặt giọt bắn xuống đất

Chọn XY cố định trong thế giới, rồi tìm cao độ mặt đất bằng độ sâu màn hình, bắt đầu từ cao độ bàn chân:

```hlsl
float3 P = float3(XY, Feet.z);
[loop] for (int J = 0; J < 5; ++J)
{
    At = Project(P);
    W = WorldAt(At.xy, DepthAt(At.xy));
    if (abs(W.z - P.z) < 1.0) { break; }
    P.z = W.z;
}
if (distance(W, P) > 9.0 + At.z * 0.012) { return O; } // bị che, hoặc là mặt đứng
```

Bỏ các điểm cách chân nhân vật dưới 48 cm. Dưới tán cây chỉ bớt số giọt, không bỏ hết; trong nhà thì bỏ hết.

## Đã thử và bỏ

| Cách | Vì sao bỏ |
|---|---|
| Đặt giọt bắn theo điểm ảnh màn hình | Giọt bám lên hông, lưng nhân vật và trượt theo camera |
| Lấy cao độ giọt bắn từ ảnh chụp từ trên xuống | Dưới tán cây ảnh chỉ thấy ngọn cây, nên trong rừng không có giọt nào chạm đất |
| Màu giọt chỉ lấy theo màu trời | Trong rừng tối giọt chìm hẳn vào nền; phải có mức sáng tối thiểu |
| Vũng nước bóng như gương | Hiện hình tháp sắc nét trong vũng, nhìn như lỗi; nâng roughness lên .10 đến .34 theo sức mưa |

## Bẫy

| Thấy | Nguyên nhân | Sửa |
|---|---|---|
| Vành khô hoặc lớp trong suốt quanh nhân vật | Phép đo độ phẳng lấy mẫu độ sâu trúng người | Bỏ qua điểm lân cận nằm trên vật gần hơn |
| Bóng người lem trong mặt ướt | Phản chiếu Lumen dò theo màn hình | `r.Lumen.Reflections.ScreenTraces 0` khi có thời tiết, trả lại khi tắt |
| Giọt bắn trên trần, sương dày trong nhà | Pháp tuyến không xét hướng nhìn; sương phủ đều | Quay pháp tuyến về camera; giảm sương 85% khi có mái |
| Đứng dưới cây bị coi là trong nhà | Tia dò mái trúng cành | Bỏ qua mesh tên `SM_Tree*` |
| Rừng mưa tối đen | Hạ nắng mà phơi sáng tự động bị chặn dưới | Nới `AutoExposureMinBrightness`, thêm skylight leaking ngoài trời |
| Không biên dịch được khi lấy độ sâu | Đường vào scene textures ở 5.9 | `Inputs.SceneTextures.SceneTextures->GetContents()->SceneDepthTexture` |
| Đã sửa mà người dùng vẫn thấy lỗi cũ | Họ mở bản đóng gói cũ | Xem đường dẫn tiến trình đang chạy trước khi tìm lỗi; sửa xong thì đóng gói lại |
| Không tìm thấy tệp csvprofile | UE tự đặt tên `Profile(ngày).csv` | Lấy tệp mới nhất trong `Saved/Profiling/CSV` |

Chỉ sửa `.usf` thì bản chạy `-game` không cần biên dịch C++, nhưng bản đóng gói phải cook lại.

## Cổng kiểm

- Về "Hiện tại": 13 giá trị gốc trở lại y nguyên, kể cả cvar phản chiếu. Đã đạt.
- Sét ở bão: các lần đánh cách nhau 10 giây. Đã đo 18,97 / 28,98 / 38,98 / 48,97 s.
- Tốc độ 1080p, RTX 3080, p50: thành 10,1 ms (gốc) và 9,7 ms (bão); rừng 11,8 và 11,2 ms. **Đo trước khi tăng số giọt bắn từ 4200 lên 8000 và đổi cách tìm mặt đất.**
- Ảnh tĩnh ở rừng, dưới tán, cổng thành, lúc chạy và xoay camera: không có vành quanh người, không có giọt trên người, có giọt trên đất.

## Chưa giải quyết

- Chưa đo lại tốc độ sau lần tăng giọt bắn; chưa thử máy yếu.
- Mới xem ảnh tĩnh, chưa có người xác nhận cảm giác chuyển động và tiếng mưa, gió, sấm.
- Giọt bắn dựa vào độ sâu màn hình nên chỉ có ở mặt đất đang nhìn thấy.
- Vết ướt dùng ảnh từ trên xuống, nên mép mái nhà không chính xác tới từng xentimét.

## Nguồn

Viết từ mã và các lượt chụp của dự án này. The Witcher 3 và Elden Ring chỉ là hướng thẩm mỹ, không lấy tài nguyên của hai game.
