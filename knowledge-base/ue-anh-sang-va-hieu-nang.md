---
name: ue-anh-sang-va-hieu-nang
description: Dùng khi chỉnh ánh sáng và phơi sáng trong Unreal theo ảnh concept, chống cháy trắng hoặc đen kịt theo vùng, đo FPS cho đúng, tối ưu bóng cây có gió, hoặc sửa hình mờ do DPI và tỉ lệ dựng hình. Từ khóa - PostProcessVolume, auto exposure, local exposure, Lumen, Virtual Shadow Maps, RIGID, TSR, dynamic resolution, bAllowHighDPIInGameMode, CSV profiler.
tools: Unreal Engine 5.9.0 (Lumen, Virtual Shadow Maps, TSR, DX12 SM6), RTX 3080 10 GB, i5-14400F, Windows 11, màn hình 2560x1440 phóng 125%
---

# Ánh sáng sau mưa, phơi sáng theo vùng, và đo rồi tối ưu tốc độ khung

## Dùng khi nào

- Cảnh ngoài trời có vùng tối (rừng) cạnh vùng sáng (đồng cỏ), nhân vật cháy trắng hoặc rừng đen.
- Cần con số FPS tin được, hoặc cảnh nhiều cây có gió bị chậm.
- Người chơi nói hình mờ trong khi ảnh chụp lại nét.

## Tóm tắt

- Cây có gió làm **bóng ảo bị vẽ lại mỗi khung**. Đặt bóng cây RIGID và giảm độ nét bóng: p95 từ 19,2 xuống 11,9 ms ở rừng (1080p, Epic).
- Chỉ tin số FPS khi **GPU rảnh trước lượt chạy** và không có bản game khác. Số 8 FPS đầu tiên của dự án này là do cửa sổ khác chiếm GPU.
- Trước khi đổi mốc gốc, xem giá trị cvar trong log. Giá trị ở `DefaultEngine.ini` thắng mức đồ họa, và đã từng làm hỏng một lượt "đo gốc".
- `auto_exposure_min/max_brightness` là **cd/m²**, không phải EV100, khi dự án không bật dải độ sáng mở rộng.
- Cháy trắng ở vùng sáng thường do phần tối trong khung kéo phơi sáng lên. Chặn bằng PostProcessVolume theo vùng cộng local exposure, và **luôn chụp lại cả vùng tối**.
- Hình mờ trên màn hình phóng 125%: bật `bAllowHighDPIInGameMode=True`. Đo bằng kích thước khung ảnh game xuất, đừng tin ini.
- `r.DynamicRes.OperationMode` mặc định là 0. Chỉ gọi `SetDynamicResolutionEnabled(true)` thì chưa có gì chạy.

## Quy trình ánh sáng

1. **Để mọi thông số trong một JSON** (`pipeline/ue_final/anh_sang.json`), khóa là tên thuộc tính UE. `dvk_sang.py` áp nó cho cả lúc dựng map lẫn lúc game đang chạy, nên thử nhanh trong game rồi ghi vào map cùng một số.
2. **Khớp concept.** Đặt ảnh game cạnh concept cùng góc, chỉnh từng nhóm. Bộ chốt cho trời dông sau mưa, nắng xiên:

   | Nhóm | Giá trị |
   |---|---|
   | Nắng | pitch −24, yaw −80; 5,5; màu 255/212/166; `light_source_angle` 2,5; `volumetric_scattering_intensity` 0,25; bóng tới 200 m |
   | Trời (SkyLight) | `real_time_capture`, 4,8, màu 232/236/242 |
   | Vòm trời | cầu Unlit `is_sky=True`, mây vẽ bằng HLSL trong node Custom, thay SkyAtmosphere và VolumetricCloud |
   | Sương | mật độ 0,005, giảm theo cao 0,12, bắt đầu 6 m, có thể tích tới 90 m; lớp hai thấp 0,075 / 2,2 / −50 cm |
   | Hậu kỳ | min 0, max 1,6, bias −0,55, tốc độ 2 lên và 1,2 xuống, bão hòa 0,86, tương phản 1,05, white temp 5900, vignette 0,35, bloom 0,4 |

3. **Tìm vùng hỏng.** Cho máy ảnh quay 8 hướng (mỗi 45 độ), đứng yên 3 s mỗi hướng cho phơi sáng ổn định, chụp hai lần: có và không có nhân vật.
4. **Đo riêng vùng nhân vật** bằng hiệu hai ảnh (`do_chay.py`, `do_cuoi.py`): % điểm có độ sáng trên 235, % điểm có kênh trên 250. Đo cả % điểm dưới 12/255 trên toàn khung ở các góc tối.
5. **Thêm PostProcessVolume theo vùng**, `priority=1`, `blend_radius` 10–12 m, chỉ ghi đè ba thuộc tính:

   | Vùng | min brightness (cd/m²) | highlight contrast | shadow contrast |
   |---|---|---|---|
   | Rừng tối | 0,06 | 0,7 | 0,8 |
   | Đồng cỏ cạnh rừng | 0,18 | 0,6 | 0,7 |

6. **Chụp lại cả hai phía của mép vùng**, rồi xem bằng mắt.

Số đo đồng cỏ, vùng nhân vật, điểm nóng nhất và góc tối nhất:

| Bản | % trên 235, hướng 180 | % trên 235, hướng 225 | % dưới 12, bìa rừng P12 | dưới 12, P13 chiều về |
|---|---|---|---|---|
| Không chặn | 5,07 | 5,35 | 7,5 | 6,8 |
| min 0,4, highlight 0,75 | 0,01 | 0,12 | **18,6** | **17,8** |
| Chốt: min 0,18, highlight 0,6, shadow 0,7 | 0,63 | 0,51 | 0,7 | 0,4 |

Bản giữa nhìn số cháy trắng thì đẹp nhất nhưng làm rừng đen kịt. Vì thế phải đo hai đầu cùng lúc.

## Quy trình đo tốc độ khung

1. **Chờ GPU rảnh:** trung bình 5 mẫu `nvidia-smi` cách nhau 1 s ≤ 12%. Ghi tải nền trước và sau lượt.
2. **Một game mỗi lượt.** Có bản khác chạy cùng lúc thì bỏ kết quả (`canh_khac()` trong `game.sh` tự ghi giờ). Ba lượt so ở bảng dưới còn tắt EcoQoS và đặt ưu tiên Above Normal cho tiến trình chạy ẩn; giữ cách này giống nhau giữa các lượt.
3. **Khóa cấu hình:** `r.VSync 0`, `t.MaxFPS 0`, `scalability 3`, độ phân giải bằng `-ResX -ResY -windowed`, tắt tự chỉnh (`-DVKNoAuto`).
4. **In lại cvar vào log ngay trong lượt**, gồm `r.ScreenPercentage` và mọi cvar đang thử. "1080p" với tỉ lệ dựng hình tự động thật ra dựng ở 73% rồi TSR phóng lên.
5. **Bỏ đoạn khởi động:** chờ 10 s sau khi vào chỗ, đo ít nhất 30–35 s. Đừng chụp ảnh trong lúc đo.
6. **Đo cả đứng yên và đi thật.** Chỗ nặng nhất của rừng (P07–P08) không trùng điểm người ta hay chụp (P06).
7. **A-B-A.** Mốc gốc trước, giữa và sau. Chênh dưới mức lệch giữa các mốc gốc (ở đây gần 1 ms) coi là nhiễu.
8. **Đọc p95 và nhóm GPU, không chỉ trung bình.** So 5% khung chậm nhất với trung bình để biết pass nào phình.

Lệnh đo bản đóng gói Development (`pipeline/dong_goi/do_ba_diem.sh`), cvar và dịch chuyển hẹn theo số khung:

```bash
    choi 230 $W/$R/log/$T.log -csvGpuStats -csvCaptureFrames=$K -ExitAfterCsvProfiling -csvExecCmds="1:scalability $MUC,2:r.VSync 0,3:t.MaxFPS 0,100:$LENH,101:Walk,300:getall CapsuleComponent RelativeLocation,301:r.ScreenPercentage,302:sg.ShadowQuality,303:sg.GlobalIlluminationQuality,304:r.SetRes,305:r.Shadow.Virtual.ResolutionLodBiasDirectional,400:Shot"
```

`$LENH` là `BugItGo x y z pitch yaw roll`, khung sau gọi `Walk`. Trong CSV, **hàng tiêu đề đầy đủ nằm ở cuối tệp** (`chuan_hoa_csv.py`, `doc_csv.py` đã xử lý). Shipping không có CSV profiler.

## Bảng thử: rừng có gió

Đi thật P01–P10, 118,6 s, 180 cm/s, editor `-game`, 1920x1080, Epic, RTX 3080:

| Cấu hình | TB (ms) | p95 (ms) | ShadowDepths TB |
|---|---|---|---|
| Gốc (hai lượt) | 14,7 / 14,6 | 19,6 / 19,2 | 6,74 / 6,71 |
| Chỉ độ nét bóng −1,5 thành −0,5 | 11,8 | 14,0 | 3,76 |
| Thêm bóng cây RIGID | 9,8 | 11,9 | 1,17 |

Từng thay đổi ở điểm nóng, chênh GPU so với ba mốc gốc cùng lượt (ms, đứng / đi):

| Đáng làm | | Gần như vô ích | |
|---|---|---|---|
| Bóng cây RIGID | −8,40 / −7,38 | Tắt gió cỏ từ 25 m | +0,03 / −0,43 |
| Tắt gió cây từ 40 m | −8,50 / −7,02 | Cỏ vẽ tới 70 m thay 110 m | +0,17 / +1,09 |
| Độ nét bóng 0 | −6,40 / −7,69 | Ngưỡng vật đổ bóng 0,04 | +0,02 / −0,28 |
| RIGID + độ nét −0,5 | −9,24 / −9,31 | Ép LOD1 cho bóng | +0,26 / −0,13 |
| Cây nền không đổ bóng | −1,66 / −2,84 | Lumen probe 24 | +0,04 / −0,16 |
| Tỉ lệ dựng hình 67% (gốc 73%) | −2,19 / −1,88 | Lumen không dò SDF từng lưới | −0,11 / +0,09 |
| TSR history 100 (gốc 200) | −0,78 / −0,59 | Tia bóng 4, ô sương 16 | khoảng −0,3 đến −0,6 |

Giải thích khớp số đo và mã nguồn: gió (WPO) làm trang bóng của Virtual Shadow Maps mất hiệu lực mỗi khung. Bóng của lưới **không Nanite** chiếm 9,55 trong 10,21 ms ShadowDepths ở điểm nóng. RIGID giữ bóng trong bộ nhớ đệm, bóng lá không còn lay theo gió. Ảnh so cùng góc: lá không thưa đi, vệt nắng gần như giữ nguyên, một góc rừng tối hơn 2,8/255.

Áp dụng:

- Mỗi component HISM của cây: `shadow_cache_invalidation_behavior = RIGID` (`b7_bong.py`, và `b5_canh.py` để lần dựng sau còn giữ).
- `Config/DefaultEngine.ini`, mục `[/Script/Engine.RendererSettings]`: `r.Shadow.Virtual.ResolutionLodBiasDirectional=-0.5`.

Bản đóng gói sau hai thay đổi: P06, đứng yên 35 s, 1080p Epic, **101,9 FPS, p95 11,3 ms, max 14,1 ms**.

## Thứ tự ưu tiên của cvar

- Giá trị trong `[/Script/Engine.RendererSettings]` (ProjectSetting) **thắng** scalability. Log ghi `was ignored as it is lower priority ... Value remains '-0.5'`: đó là bằng chứng nó đang có tác dụng, không phải lỗi.
- Hệ quả: đặt cvar ở đó thì đổi Low hay Epic đều không ảnh hưởng tới nó.
- Thử tạm một lượt: `-dpcvars=<tên>=<giá trị>` hoặc gõ console, đừng sửa ini rồi quên.
- C++ của game đặt bằng `ECVF_SetByGameSetting` ; mức này thấp hơn ProjectSetting, nên ini của dự án vẫn thắng **(kiến thức chung)**.

## Hình mờ, DPI và tự vừa màn hình

Chuỗi nguyên nhân đã đo: Windows phóng 125% → game không khai DPI nên nhận 2048x1152 → Windows kéo giãn lên 2560x1440 → bên trong lại chỉ dựng khoảng 72%. Ảnh chụp từ game vẫn nét nên dễ kết luận nhầm.

1. `Config/DefaultEngine.ini`: `[/Script/Engine.UserInterfaceSettings]`, `bAllowHighDPIInGameMode=True`. Phải cook lại.
2. Kiểm bằng **cỡ ảnh game xuất** và `pipeline/dong_goi/cua_so.ps1` (tiến trình đo tự khai DPI). `GameUserSettings.ini` và `r.SetRes` vẫn ghi 2048x1152 dù khung thật đã là 2560x1440.
3. Tự vừa máy khi bắt đầu chơi (`Source/DaoVongKiem/DVKGameMode.cpp`): đặt độ phân giải thật, cửa sổ không viền; chọn mức một lần cho mỗi GPU (từ 25-12-2026 theo bộ nhớ card: từ 9 GB là Epic, từ 7 GB là High, còn lại Medium; đoạn mã dưới là bản cũ dùng benchmark); không cho GI và phản xạ xuống dưới High để không mất Lumen; bật dynamic resolution.

```cpp
		// Chỉ dò sức máy khi chưa dò hoặc đã đổi card đồ họa.
		FString LastGpu;
		GConfig->GetString(TEXT("DVK"), TEXT("AutoGpu"), LastGpu, GGameUserSettingsIni);
		const bool bBench = LastGpu != GRHIAdapterName;
		if (bBench)
		{
			S->RunHardwareBenchmark();
			// Không xuống dưới High ở hai mục này: thấp hơn là mất Lumen, ánh sáng rừng sẽ khác hẳn.
			S->SetGlobalIlluminationQuality(FMath::Clamp(S->GetGlobalIlluminationQuality(), 2, 3));
			S->SetReflectionQuality(FMath::Clamp(S->GetReflectionQuality(), 2, 3));
// ...
			GConfig->SetString(TEXT("DVK"), TEXT("AutoGpu"), *GRHIAdapterName, GGameUserSettingsIni);
		}
// ...
		// Độ nét bên trong tự đổi giữa hai mức; trần giữ quanh 1440 dòng để màn hình 4K không quá tải bộ nhớ.
		const int32 Lines = bForcedSize ? FMath::Max(S->GetScreenResolution().Y, 720) : FMath::Max(M.PrimaryDisplayHeight, 720);
		const float MaxPct = FMath::Clamp(1440.f / Lines * 100.f, 50.f, 100.f);
		const float MinPct = FMath::Clamp(720.f / Lines * 100.f, 35.f, MaxPct);
		auto Set = [](const TCHAR* Name, float V) { if (IConsoleVariable* C = IConsoleManager::Get().FindConsoleVariable(Name)) { C->Set(V, ECVF_SetByGameSetting); } };
		Set(TEXT("r.DynamicRes.OperationMode"), 1.f); // mặc định engine là 0, tắt hẳn
		Set(TEXT("r.DynamicRes.MinScreenPercentage"), MinPct);
		Set(TEXT("r.DynamicRes.MaxScreenPercentage"), MaxPct);
		Set(TEXT("r.DynamicRes.FrameTimeBudget"), 13.3f); // nhắm khoảng 75 khung/giây, còn dư so với ngưỡng 60
		S->SetDynamicResolutionEnabled(true);
		S->ApplySettings(true);
```

Trần độ nét đặt quanh 1440 dòng, sàn 720 dòng, nhắm 13,3 ms. Lần mở đầu tốn thêm khoảng 4 s vì benchmark. Tắt nó ở mọi lượt đo.

## Công thức dùng lại

**PPV theo vùng, hộp đúng kích thước** (`pipeline/ue_final/b5_canh.py`). Đọc kích thước hộp gốc rồi chia ra scale, đừng đoán:

```python
    for nhom, ten in (('vung_rung', 'PPV_Rung'), ('vung_dong', 'PPV_Dong')):
        if nhom not in P: continue
        v = P[nhom]; q = sinh(unreal.PostProcessVolume, tuple(v['tam']), ten=ten, tm='Lighting'); g0, g1 = q.get_actor_bounds(False); N.log(ten, 'hộp gốc', g1)
        if min(g1.x, g1.y, g1.z) < 1: N.loi(ten, 'không có hộp, không giới hạn được vùng')
        else: q.set_actor_scale3d(V(*(n/g for n, g in zip(v['nua'], (g1.x, g1.y, g1.z)))))
        dat(q, unbound=False, blend_radius=float(v['chuyen']), priority=1.0, tags=[ten]); co[ten] = q; g0, g1 = q.get_actor_bounds(False); N.log(ten, 'tâm', g0, 'nửa cạnh', g1)
```

**Áp thuộc tính hậu kỳ** (`pipeline/ue_final/dvk_sang.py`). Quên `override_` thì giá trị nằm đó mà không có tác dụng:

```python
    for nhom, ten in (('hau_ky', 'PostProcessVolume'), ('vung_rung', 'PPV_Rung'), ('vung_dong', 'PPV_Dong')):      # PPV_Rung: lay() phải tìm theo nhãn
        t = P.get(nhom, {}); t = t.get('hau_ky', {}) if nhom != 'hau_ky' else t
        p = lay(ten) if t else None
        if p is None: continue
        st = p.get_editor_property('settings')
        for k, x in t.items(): st.set_editor_property('override_'+k, True); st.set_editor_property(k, _gia(k, x))
        p.set_editor_property('settings', st)
```

**GPU có rảnh không** (`pipeline/dong_goi/game.sh`):

```bash
gpu_ranh() { local s=0 i; for i in 1 2 3 4 5; do s=$((s+$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | head -1))); sleep 1; done; GPU_TB=$((s/5)); [ $GPU_TB -le ${NGUONG_GPU:-12} ]; }
```

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Coi min/max brightness là EV100, thử −0,6 | vô nghĩa | đơn vị thật là cd/m², 0 nghĩa là không chặn | khi bật `ExtendDefaultLuminanceRange` |
| Chặn cháy trắng bằng min 0,4 | hết cháy, rừng nhìn từ bìa đen 18,6% | quá tay | cảnh không có vùng tối |
| Tắt `r.AllowStaticLighting` để dùng AO vật liệu với Lumen | rừng tối thêm (7,0 lên 9,8% ở P06), cỏ hiện đốm lặp, vỏ cây nhân AO hai lần | hoa văn không rõ hơn | khi vật liệu dựng từ đầu cho cách này |
| SkyAtmosphere + VolumetricCloud | trời dông kém giống concept hơn vòm trời vẽ tay | vòm trời rẻ và chỉnh được từng màu | cảnh cần đổi giờ trong ngày |
| Tắt gió cây ở xa thay cho RIGID | nhanh tương đương | cây ở xa đứng im | khi bóng lá phải lay |
| Kết luận tốc độ từ hai lượt một lần | cùng cấu hình ra 15,2 và 23,8 ms | nền máy đổi | không nên |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| FPS thấp bất ngờ (8 FPS, 125 ms) | cửa sổ game khác không giới hạn khung chiếm 95% GPU, cộng shader đang dựng | kiểm `nvidia-smi`; đo lại cùng chỗ khi rảnh ra 14–16 ms |
| Bản "gốc" nhanh hơn dự kiến | ini vừa bị sửa trước lượt đo | tìm `Value remains` trong log |
| Material AO không có tác dụng | dự án để static lighting bật, shader base pass không ghi AO vật liệu | nhân AO vào màu, hoặc bỏ |
| Xem GBuffer AO thấy trắng rồi kết luận | chế độ xem trắng cả khi AO đang chạy | A/B bằng ảnh thường |
| Da đỏ gắt ở mép bóng | cường độ SSS 1 | hạ còn 0,25 |
| Đổi thông số đèn lúc chơi, cảnh không đổi | chỉ ghi thuộc tính | gọi `set_intensity` |
| Dynamic resolution không chạy | `r.DynamicRes.OperationMode` = 0 | đặt 1 |
| p95 lấy nhầm lượt khác | nhiều CSV trong cùng thư mục | xóa `Saved/Profiling` trước mỗi lượt |

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Cháy trắng trên nhân vật | ≤ 1% điểm trên 235, 8 hướng | hiệu ảnh có và không nhân vật | cỏ lay lọt vào vùng; lọc nhiễu trước |
| Vùng tối còn chi tiết | % dưới 12/255 không tăng so với trước | cùng góc, trước và sau | góc vốn không có điểm tối (P15) không chứng minh được gì |
| Tốc độ | TB ≥ 60 FPS, p95 ≤ 16,7 ms, ≥ 30 s | `do_ba_diem.sh`, `perf.py` | số trên editor không thay được bản đóng gói |
| GPU rảnh | ≤ 12% trước lượt | `gpu_ranh()` | đo lúc game vừa tắt vẫn còn cao |
| Khung thật bằng màn hình | 2560x1440 trên màn 1440p | cỡ ảnh game xuất, `cua_so.ps1` | script không khai DPI sẽ tự đo sai |

## Chưa giải quyết

- RIGID cùng độ nét −0,5 mới đo **một** lượt đi thật; khung lẻ dài nhất vẫn 33,7 ms, chưa rõ nguyên nhân. Chưa đo nhấp nháy bóng khi chuyển động.
- P14, P18 và đoạn đi rừng chưa đo trên bản đóng gói.
- Phần tự vừa máy chưa thử ở 1080p, 4K, máy yếu, và chưa xem độ nét có dao động nhìn thấy được không. Lượt so độ nét 62,5–100% ở 1440p (`do_net.sh`) bị ngắt giữa chừng.
- Phơi sáng mới đo khi đứng yên từng hướng, chưa đo lúc quay liên tục.

## Bài học từ làng chợ cháy (31-12-2026)
Đo 1080p, RTX 3080, chạy từ editor với `-game`, 32 giây mỗi điểm.

| Điểm | Map cũ, đầu đêm | Map cũ, đo lại cuối đêm | Có làng, cuối đêm |
|---|---|---|---|
| P06 rừng | 9,3 ms | 12,2 ms | 12,2 ms |
| P10 | 8,3 ms | 10,9 ms | 11,0 ms |
| Chợ | 8,0 ms | 10,5 ms | 10,8 ms |

- **So với mốc đo từ trước đã dẫn tới nghi oan cho làng.** Đo lại map cũ trên đúng bản mã hiện tại mới thấy làng chỉ tốn 0 đến 0,3 ms.
- Phần chậm thêm 2 đến 3 ms ở mọi điểm **chưa rõ nguyên nhân**: mã mới, vật liệu dựng lại hoặc trạng thái máy.
- Ẩn lưới theo tiền tố tên (`nhom` với `cull` trong `trong_game.py`) và tắt sương cho câu trả lời nhanh trước khi phải tráo map.
- 40 con vật bằng C++ tốn khoảng 0,12 ms mỗi khung.

## Bài học từ lâu đài đổ nát (01-01-2027)

Đo 1080p, RTX 3080, chạy từ editor với `-game`, máy rảnh; trung bình mỗi khung.

| Điểm | Trước khi gộp mã phép | Bản cuối, đủ đồ đã sơn |
|---|---|---|
| P06 rừng | 8,3 ms | 8,9 ms |
| P14 | 7,6 ms | 8,5 ms |
| Sảnh ngai | 8,4 ms | 8,8 ms |

- Bảng trên đo **trước khi** tắt Lumen async. Tắt đi thì chậm thêm khoảng 1 ms (P14 bản gói: 90 xuống 82 hình/giây). Chưa đo lại trong lâu đài.
- Tòa nhà nhiều phòng không nặng bằng rừng: chỗ chậm nhất vẫn là P06.
- **Chùm nắng qua lỗ mái** cần cả ba: lỗ thủng thật trên lưới, sương thể tích, và phơi sáng riêng trong nhà. Chưa thử bỏ từng thứ **(suy ra)**.

## Nguồn

- Báo cáo: `kit/reports/U1/01/report.md`, `A21\03\report.md`, `A24\01\perf.json`, `A24\01\do_1080p.txt`.
- Script: `pipeline/ue_final/` (`anh_sang.json`, `dvk_sang.py`, `b2_troi.py`, `b5_canh.py`, `b7_bong.py`, `do_chay.py`, `do_cuoi.py`, `doc_csv.py`), `pipeline/a12/fps/` (`chay.sh`, `do_game.py`), `pipeline/dong_goi/` (`do_ba_diem.sh`, `do_net.sh`, `chuan_hoa_csv.py`, `perf.py`, `game.sh`, `cua_so.ps1`).
- Mã: `game/DaoVongKiem/Source/DaoVongKiem/DVKGameMode.cpp`.
