# L10: tiếng và không khí

Trạng thái: 34 tệp WAV đã có và qua phép đo. **Chưa ai nghe.** Các đoạn mã và thông số dưới đây là đề xuất, chưa chạy trong Unreal.

## Tiếng

| Tiếng | Bản | Độ to đích trong game (dB) |
|---|---|---|
| Quạ kêu | 6 | -24 |
| Chim vỗ cánh | 3 | -27 |
| Mòng biển | 4 | -26 |
| Chuột chít | 4 | -32 |
| Xích biển hiệu | 4, và 1 bản lặp 26 giây | -30, bản lặp -36 |
| Bước trên sàn gỗ | 5 | -23 |
| Bước trên đá lát | 5 | -23 |
| Sóng ở cầu tàu, lặp 32 giây | 1 | -28 |
| Gió lùa nhà trống, lặp 36 giây | 1 | -33 |

Mốc so sánh có sẵn: bước đá -23, nền sóng -27, nền gió -31. Phép đo kiểm định dạng, đỉnh, độ lệch 0, trọng tâm phổ, độ khác nhau giữa các bản và mép nối vòng lặp: không lỗi. Số đo chỉ nói tệp đúng kỹ thuật, không nói tiếng nghe giống thật. Tiếng quạ và mòng biển là tổng hợp, có nguy cơ nghe giả nhất; nếu không đạt thì thay bằng bản thu CC0, giữ nguyên tên tệp.

Số đo: `audio/lang/am_lang.json`. Nguồn: `audio/lang/NGUON.md`. Ảnh: `song_*.png`.

## Nối âm (tệp của người khác, chưa sửa)

**1. Nhập.** Trong `chinh()` của `b7_am_thanh.py`, nối thêm danh sách `am` của `audio/lang/am_lang.json` vào danh sách đọc từ `audio.json`. Đường dẫn `tep` đã tính từ `audio/`. Thêm `'buoc_go', 'buoc_lat'` vào nhóm `SC_Buoc`. Tiếng thú do `DVKFauna.cpp` tự nạp theo tên, và truyền suy giảm riêng. Không có tham chiếu cứng tới các tệp này, nên `/Game/DVK/V2/Audio` phải nằm trong danh sách luôn đóng gói (bốn nền và bước chân đang có cũng cần như vậy).

**2. Bước chân.** `tao_su_kien.py` thêm hai nhóm vào `DVK_AUDIO_NAMES`:

```cpp
{ TEXT("buoc_go"), TEXT("SFX_Lang_Buoc_Go_01") }, \   // tới _05
{ TEXT("buoc_lat"), TEXT("SFX_Lang_Buoc_Lat_01") }, \ // tới _05
```

`FDVKAudio::Surface()`: thêm `P.bReturnFaceIndex = true;` cạnh `bReturnPhysicalMaterial`, rồi chèn trước dòng xét `Terrain`:

```cpp
if (N.StartsWith(TEXT("SM_Lang")) || N.StartsWith(TEXT("SM_Pho")))
{
	int32 Muc = 0;
	const UMaterialInterface* M = C->GetMaterialFromCollisionFaceIndex(H.FaceIndex, Muc);
	const FString V = M ? M->GetName() : FString();
	if (V.Contains(TEXT("VanGo")) || V.Contains(TEXT("GoDam")) || V.Contains(TEXT("GoChay"))) { return TEXT("buoc_go"); }
	if (V.Contains(TEXT("BunTro")) || V.Contains(TEXT("Rom"))) { return TEXT("buoc_dat"); }
	if (N.StartsWith(TEXT("SM_Pho")) || V.Contains(TEXT("DaLat"))) { return TEXT("buoc_lat"); }
	if (N.Contains(TEXT("CauTau"))) { return TEXT("buoc_go"); }
	return TEXT("buoc_da");
}
```

Cần `#include "Materials/MaterialInterface.h"`. Điều kiện: tên MI giữ chữ của bộ (`MI_LangVanGo`...). Tia đang dùng va chạm chi tiết nên có số mặt; khối thô `MI_Tho_*` sẽ rơi về `buoc_lat` hoặc `buoc_da`.

`DVKGroundMap.inl` không cần đổi: phố là lưới `SM_Pho_*` nằm trên địa hình nên đoạn trên đã nhận ra. Chỉ khi phố chuyển thành màu đỉnh địa hình thì mới thêm ký tự `l` trong `tao_mat_dat.py` và một nhánh trong `GroundAt()`.

**3. Nền theo chỗ.** Không thêm vào `GDVKZones` (bảng bốn cột, đổi là phải đổi cả bản ghi âm). Đặt `AmbientSound` trong `b5_canh.py`:

```python
def am_cho(ten, tep, vt, trong, tat):
    a = sinh(unreal.AmbientSound, vt, ten=ten, tm='Audio'); c = a.get_component_by_class(unreal.AudioComponent)
    s = c.get_editor_property('attenuation_overrides')
    dat(s, attenuate=True, spatialize=True, attenuation_shape=unreal.AttenuationShape.SPHERE, attenuation_shape_extents=V(trong, 0, 0), falloff_distance=tat)
    dat(c, sound=EAL.load_asset(B.UE+'/Audio/'+tep), override_attenuation=True, attenuation_overrides=s)
```

- `AMB_Lang_CauTau_Loop`: giữa cầu tàu, trong 1.200, tắt thêm 2.500 cm.
- `AMB_Lang_GioNha_Loop`: hiệp hội, nhà nguyện, kho, mỗi nơi một nguồn ở tâm nhà cao 3 m, trong 500, tắt thêm 900 cm.
- `AMB_Lang_BienHieu_Loop`: quán rượu, quán ăn, hiệp hội, tại móc biển, trong 200, tắt thêm 1.400 cm. Bốn bản lẻ `SFX_Lang_BienHieu_*` dành cho lúc biển bị chạm.

## Sương thấp ở bãi trận

Dùng ba `LocalFogVolume`, không đụng tới sương chung của cảnh. Tính năng này mặc định bật trong bản engine 5.9. Thêm vào `anh_sang.json`:

```json
"suong_bai": {
  "tam": [[-2800, 16500, 400], [-2600, 18600, 300], [-4500, 14200, 480]],
  "ti_le": [5.0, 5.0, 4.4],
  "radial_fog_extinction": 0.35,
  "height_fog_extinction": 0.30,
  "height_fog_falloff": 1700.0,
  "height_fog_offset": 0.0,
  "fog_phase_g": 0.25,
  "fog_albedo": [0.80, 0.84, 0.88, 1],
  "fog_start_distance": 1200.0
}
```

Tỉ lệ 5 là bán kính 25 m. Độ dốc 1700 làm sương loãng đi còn khoảng một phần ba sau mỗi 1,5 m chiều cao, nên chân người và cọc chông mờ, đầu vẫn rõ. Đất ở đây dốc khoảng 1,5 m trên 12 m về phía biển, vì vậy phải chỉnh `tam` Z bằng mắt. Mỗi khối luôn là hình cầu; kéo dẹt không có tác dụng vì engine lấy trục lớn nhất.

`b5_canh.py`: với mỗi tâm, `sinh(unreal.LocalFogVolume, ...)`, `set_actor_scale3d(V(s, s, s))`, rồi đặt các khóa còn lại lên `LocalFogVolumeComponent`. `dvk_sang._gia` đã đổi mảng bốn số thành màu. Nếu đo thấy tốn, bỏ khối thứ ba trước.

## Tàn tro bay trong phố

Tro xám nguội, không phát sáng. Dùng 240 tấm phẳng trong một lưới instance, chuyển động nằm trong vật liệu, không Niagara, không tính toán trên CPU, không bóng.

- Lưới `/Engine/BasicShapes/Plane`, cỡ 0,010 đến 0,022 (1,0 đến 2,2 cm), rải dọc `bo_cuc.PHO`, lệch ngang tối đa 5 m, cao 4 m trên mặt đất, hạt giống cố định. Khoảng cách tắt 35 m.
- Vật liệu `M_TanTro`: đục, hai mặt, màu (0,16, 0,155, 0,15), nhám 1, độ dời đỉnh trong hệ thế giới:

```hlsl
// WP: WorldPosition không kèm độ dời, TT: ObjectPositionWS của instance, T: Time, Rand: PerInstanceRandom
float u = frac(T*.028 + Rand), k = smoothstep(0, .08, u)*smoothstep(1, .92, u); float3 l = WP - TT;
float g = T*(1.1 + Rand) + Rand*40, s, c; sincos(g, s, c);
float3 q = float3(l.x*c, l.y, l.x*s)*k;
return q - l + float3(45*sin(T*.31 + Rand*50) + 70*u, 35*sin(T*.23 + Rand*90), -380*u);
```

Mỗi mảnh rơi 3,8 m trong khoảng 36 giây, thu nhỏ về 0 ở hai đầu nên không thấy lúc quay vòng. Đặt `max_world_position_offset_displacement` 450 để không bị cắt nhầm. Thử 240 mảnh trước; chỉ tăng nếu chủ dự án thấy quá thưa.

## Chưa đạt, chưa chắc

- Chưa nghe bằng tai, chưa cân với nhạc nền và tiếng kiếm trong game.
- Sương và tro mới là thông số tính trên giấy, chưa có ảnh.
