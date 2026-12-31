---
name: ue-gameplay-cpp
description: Dùng khi viết hoặc sửa nhân vật góc nhìn thứ ba trong Unreal chỉ bằng C++ (không Blueprint, không asset input), gồm Enhanced Input tạo trong mã, tay cầm Xbox, chuỗi đòn, nhảy, camera, bảng phím Slate, lưu tùy chỉnh, và máy thử tự bấm phím. Từ khóa - UInputMappingContext, SpringArm, dynamic montage, SetIgnoreInput, InputKey, GConfig.
tools: Unreal Engine 5.9.0, C++ (VS 2022 BuildTools, Windows SDK 26100), Windows 11, tay cầm kiểu Xbox
---

# Nhân vật góc nhìn thứ ba chỉ bằng C++, có máy thử tự động

## Dùng khi nào

- Agent không mở được editor để kéo node, nên mọi thứ phải nằm trong tệp chữ, biên dịch và thử bằng dòng lệnh.
- Cần chứng minh điều khiển chạy đúng mà không ngồi bấm tay.

## Tóm tắt

- Tạo `UInputAction` và `UInputMappingContext` bằng `NewObject` trong mã. Không cần asset nào, diff đọc được.
- Mọi động tác khóa điều khiển phải có **hai đường thoát**: end delegate của montage và một timer dự phòng dài hơn clip 0,75 s.
- Chuỗi đòn chỉ nhớ **một** lần bấm chờ. Nối đòn tại một mốc trong clip, đừng đợi clip hết.
- Camera theo tay cầm dùng `FApp::GetDeltaTime()` (giờ thật). Dùng giờ game thì quay chậm làm camera ì theo.
- SpringArm mặc định bật ra trong một khung khi hết vật cản. Co ngay, dãn dần: 205 xuống khoảng 30 cm mỗi khung.
- Máy thử bơm phím qua `PlayerController::InputKey`, nên đi qua đúng Enhanced Input như người chơi. Đừng gọi thẳng hàm xử lý.
- Chặn chuột, phím thật trong lượt thử (`SetIgnoreInput(true)`), và để lượt thử không đọc, không ghi tùy chỉnh của người chơi.
- Asset thiếu thì hiện hình tạm và ghi log, đừng crash. Đường dẫn nạp bằng chuỗi phải ép cook.

## Quy trình

Ví dụ ở `game/DaoVongKiem` (viết tắt `<UE>`). Mã ở `<UE>\Source\DaoVongKiem`.

1. **Module.** `DaoVongKiem.Build.cs` cần `Core, CoreUObject, Engine, InputCore, EnhancedInput, AnimGraphRuntime, Slate, SlateCore, PhysicsCore, RHI, ApplicationCore`.
2. **`Config/DefaultInput.ini`**: `DefaultPlayerInputClass=/Script/EnhancedInput.EnhancedPlayerInput`, `DefaultInputComponentClass=/Script/EnhancedInput.EnhancedInputComponent`, `bCaptureMouseOnLaunch=True`, `DefaultViewportMouseCaptureMode=CapturePermanently_IncludingInitialMouseDown`, `DefaultViewportMouseLockMode=LockOnCapture`, `ConsoleKeys=None`.
3. **Thông số khởi đầu** (nhân vật cao khoảng 196 cm), trong constructor của `DVKKnight.cpp`:

   | Nhóm | Giá trị |
   |---|---|
   | Capsule | bán kính 34, nửa cao 98; mesh hạ 98, xoay yaw −90 |
   | Di chuyển | đi 180, chạy 320 cm/s; gia tốc và hãm 1400; ma sát 7; xoay 540 độ/s; bậc 45 cm; dốc 50 độ |
   | Camera | tay 300 cm, gốc cao 62, lệch vai (0, 42, 8), đầu dò 14, lag 14 tối đa 40 cm, FOV 75, pitch −70 đến 35 |
   | Nhìn | chuột 0,07 mỗi đơn vị; tay cầm 170/110 độ/s, bình phương độ đẩy |

   Tốc độ đi, chạy lấy từ DataAsset để khớp clip. Đồ thị animation và chống trượt chân nằm ở [ghep-animation](ghep-animation.md).
4. **Input.** `BuildInput()` gọi ở cả `PawnClientRestart` và `SetupPlayerInputComponent`, đầu hàm có `if (IMC) return`. Nút nào cần chạy cả khi game tạm dừng thì đặt `bTriggerWhenPaused = true`. Thêm mapping context trong `PawnClientRestart`.
5. **Bảng phím:**

   | Bàn phím | Tay cầm | Việc |
   |---|---|---|
   | WASD, chuột | cần trái, cần phải | đi, xoay camera |
   | giữ Shift | giữ RT hoặc LB | chạy |
   | chuột trái / phải | X / Y | chuỗi 4 đòn / chém mạnh |
   | Q hoặc Ctrl trái | B | lướt né 8 hướng |
   | phím cách | A | nhảy |
   | F | D-pad xuống | chống kiếm, nhấc kiếm |
   | T / H / Esc | View / Menu / không có | quay chậm / bảng phím / thoát |
   | - và + | D-pad lên, phải | tốc độ chuột; đảo camera dọc, ngang |

6. **Động tác** theo mục "Chuỗi đòn, nhảy" dưới đây.
7. **Biên dịch** bằng `pipeline/ue_build.bat` (`-WaitMutex -NoHotReloadFromIDE`). Đóng mọi bản game chạy từ editor của dự án này trước, vì nó giữ DLL.
8. **Thử bằng máy:** `-game -RenderOffscreen ... -DVKTest -DVKMode=<chế độ> -DVKOut=<thư mục>`. Đọc `test_log.txt`, `slash_test.csv`, `route_test.csv`, rồi xem video quay ở lượt khác.

## Chuỗi đòn, nhảy và quỳ

- **Lướt né** (`DVKDash.cpp`): phím chỉ ghi giờ bấm, `TryDash` xét trong Tick và nhớ 0,30 s. Được ngắt đòn đánh khi đã qua mốc nối, và được lướt tiếp sau 0,43 s. Chi tiết clip và bảng tốc độ: [ghep-animation](ghep-animation.md), mục 16.
- **Khựng ở đỉnh đòn:** hạ tốc độ montage, và nhân cùng hệ số vào tốc độ capsule. Quên vế sau là chân trượt.
- **Hiệu ứng thử nghiệm để sau cờ** (`-DVKHeavyFX`): đối tượng chỉ được tạo khi có cờ, nên game thường không đổi và gỡ dễ.

- **Đứng chém:** toàn thân, `ETriggerEvent::Started` nên giữ chuột chỉ ra một nhát. Bấm trong lúc chém chỉ đặt `bComboQueued`.
- **Nối đòn:** tới `ChainAt` (mốc riêng của clip, hoặc đỉnh đòn + 0,15 s) mà có lệnh chờ thì phát đòn kế, trộn 0,05–0,067 s. Xoay về hướng cần đẩy 900 độ/s nếu người chơi đẩy cần trong 0,12 s gần nhất.
- **Đang đi mà chém:** chỉ thân trên, chân đi tiếp. Bấm tiếp thì đứng lại và vào đòn có tư thế đầu khớp nhất (`UpperNext`: bộ 4 đòn vào đòn ba, bộ 5 đòn cũ vào đòn hai).
- **Không bấm nữa mà đẩy cần:** qua mốc nối 0,2 s là bỏ phần thu kiếm, đi luôn. Đây là thứ làm điều khiển hết cảm giác "dính".
- **Đi theo clip không dùng root motion:** trong lúc chém đặt ma sát và hãm bằng 0, mỗi Tick ghi `Velocity` theo bảng tốc độ 30 mẫu/giây xuất cùng clip.
- **Nhảy:** capsule không rời đất (`JumpZVelocity=0`), độ cao nằm trong clip. Hợp cho cảnh không cần nhảy qua vật; không hợp nếu cần nhảy lên bậc.
- **Nhảy khi đang chạy:** vào clip ở `LeaveTime + 0,04`, trộn 0,10 s, giữ tốc độ ngang tới lúc chạm đất. Chạm đất 0,1 s mà còn giữ phím thì đi tiếp.
- **Đỉnh đòn:** FOV chúi 5 độ rồi về trong 0,3 s, rung tay cầm 0,16 s.
- **Quỳ:** hạ `Arm->TargetOffset.Z` theo cao độ xương hông bằng `CriticallyDampedSmoothing` (0,18 s xuống, 0,35 s lên). Chém mạnh thì đón trước 0,4 s theo vận tốc hông.

### Thêm một bộ vũ khí khác vào cùng nhân vật (giáo)
Mã ở `game/DaoVongKiem/Source` (chung với kiếm).
- **Mọi clip và số liệu nằm trong một DataAsset.** Bộ mới là một DataAsset mới có cờ `bSpear`; đổi vũ khí là đổi DataAsset. Cờ dòng lệnh `-DVKGiao` chọn bộ giáo; không có thì cầm kiếm.
- **Quãng đi hai chiều** (`FDVKMove::Path`): mảng (trước, phải) tính bằng cm, 60 mẫu/giây, xuất cùng clip. Mỗi Tick lấy hiệu quãng đường của đúng khung đó chia cho thời gian, nên tổng quãng đi khớp clip. Hợp cho đòn vừa tiến vừa lệch ngang, hơn bảng tốc độ một chiều.
- **Đòn mạnh nối giữa chuỗi:** bấm lúc đang đánh thì nhớ lại, tới mốc nối mới phát. Nối từ đòn cuối chuỗi thì bỏ đoạn vào đòn (`HeavyEntry`).
- **Phải tắt cho vũ khí mới:** ép tay cầm kiếm (`bTuck`), hiệu ứng riêng của kiếm.
- **Vũ khí dài thì lùi camera:** tay camera 430 cm cho giáo 285 cm, kiếm 300.
- Né 4 hướng: đẩy chéo thì dùng né tới hoặc lui và xoay người cho đúng hướng.
- Clip nghỉ có thế thủ quay lệch 40°: bù bằng phép xoay lúc xuất (`xoay=-40` trong `u1_xuat.py`), không bù trong C++.

## Công thức dùng lại

**Input trong mã** (`<UE>\Source\DaoVongKiem\DVKKnight.cpp`):

```cpp
	if (IMC) { return; }
	auto MakeIA = [this](const TCHAR* Name, EInputActionValueType Type) {
		UInputAction* A = NewObject<UInputAction>(this, Name);
		A->ValueType = Type;
		return A; };
	IA_Move  = MakeIA(TEXT("IA_Move"), EInputActionValueType::Axis2D);
// ...
	IA_Slow->bTriggerWhenPaused = IA_Legend->bTriggerWhenPaused = true;
// ...
	IMC = NewObject<UInputMappingContext>(this, TEXT("IMC_DVK"));
	auto Neg = [this] { return NewObject<UInputModifierNegate>(IMC); };
	auto Swz = [this] { UInputModifierSwizzleAxis* S = NewObject<UInputModifierSwizzleAxis>(IMC); S->Order = EInputAxisSwizzle::YXZ; return S; };
	IMC->MapKey(IA_Move, EKeys::D);
	IMC->MapKey(IA_Move, EKeys::A).Modifiers.Add(Neg());
	IMC->MapKey(IA_Move, EKeys::W).Modifiers.Add(Swz());
	{ FEnhancedActionKeyMapping& K = IMC->MapKey(IA_Move, EKeys::S); K.Modifiers.Add(Neg()); K.Modifiers.Add(Swz()); }
	IMC->MapKey(IA_Look, EKeys::Mouse2D);
// ...
	auto Dead = [this] { UInputModifierDeadZone* Z = NewObject<UInputModifierDeadZone>(IMC); Z->LowerThreshold = 0.2f; Z->UpperThreshold = 0.95f; Z->Type = EDeadZoneType::Radial; return Z; };
	IMC->MapKey(IA_Move, EKeys::Gamepad_Left2D).Modifiers.Add(Dead());
	IMC->MapKey(IA_LookPad, EKeys::Gamepad_Right2D).Modifiers.Add(Dead());
```

**Gắn mapping context** (cùng tệp):

```cpp
void ADVKKnight::PawnClientRestart()
{
	Super::PawnClientRestart();
	BuildInput();
	if (APlayerController* PC = Cast<APlayerController>(GetController()))
	{
		if (UEnhancedInputLocalPlayerSubsystem* Sub = ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PC->GetLocalPlayer()))
		{
			if (!Sub->HasMappingContext(IMC)) { Sub->AddMappingContext(IMC, 0); }
		}
		if (!FParse::Param(FCommandLine::Get(), TEXT("DVKTest")))
		{
			PC->SetInputMode(FInputModeGameOnly());
			PC->SetShowMouseCursor(false);
		}
		PC->PlayerCameraManager->ViewPitchMin = -70.f;
		PC->PlayerCameraManager->ViewPitchMax = 35.f;
	}
}
```

**Cần máy co ngay, dãn dần** (`<UE>\Source\DaoVongKiem\DVKSpringArm.h`, dùng nguyên được):

```cpp
// Cần máy: gặp vật cản thì co ngay để không xuyên, hết vật cản thì dãn dần thay vì bật ra trong một khung.
UCLASS()
class UDVKSpringArm : public USpringArmComponent
{
	GENERATED_BODY()
public:
	UPROPERTY(EditAnywhere) float ReturnSpeed = 4.f;
protected:
	virtual FVector BlendLocations(const FVector& Desired, const FVector& Hit, bool bHit, float DeltaTime) override
	{
		const FVector Origin = GetComponentLocation() + TargetOffset;
		const double Full = FVector::Dist(Desired, Origin);
		const float Free = bHit && Full > 1.0 ? (float)FMath::Clamp(FVector::Dist(Hit, Origin) / Full, 0.0, 1.0) : 1.f;
		Ratio = Ratio < 0.f || Free < Ratio ? Free : FMath::FInterpTo(Ratio, Free, DeltaTime, ReturnSpeed);
		return Origin + (Desired - Origin) * Ratio;
	}
private:
	float Ratio = -1.f;
};
```

**Camera tay cầm theo giờ thật** (`DVKKnight.cpp`):

```cpp
void ADVKKnight::OnLookPad(const FInputActionValue& V)
{
	APlayerController* PC = Cast<APlayerController>(Controller);
	if (!PC || !PC->PlayerCameraManager) { return; }
	// Theo giờ thật: quay chậm không làm camera chậm theo. Bình phương để chỉnh nhẹ cho mịn.
	const FVector2D In = V.Get<FVector2D>();
	const FVector2D Sign(bInvertPadX ? -1. : 1., bInvertPadY ? -1. : 1.);
	const FVector2D D = In * Sign * In.Size() * PadLookRate * FMath::Min(FApp::GetDeltaTime(), 0.05);
	FRotator R = PC->GetControlRotation();
	R.Yaw += D.X;
	R.Pitch = FMath::Clamp(FRotator::NormalizeAxis(R.Pitch) + D.Y, (double)PC->PlayerCameraManager->ViewPitchMin, (double)PC->PlayerCameraManager->ViewPitchMax);
	PC->SetControlRotation(R);
}
```

**Khóa có lối thoát dự phòng** (`DVKKnight.cpp`):

```cpp
	if (bLock)
	{
		bSlashing = true;
		ActiveSlash = M;
		End.BindUObject(this, &ADVKKnight::OnMontageEnded);
		GetWorldTimerManager().SetTimer(SlashTimer, this, &ADVKKnight::OnSlashWatchdog, (M->GetPlayLength() - Start) / FMath::Max(Mv.PlayRate, 0.1f) + 0.75f, false);
	}
// ...
void ADVKKnight::OnMontageEnded(UAnimMontage* M, bool bInterrupted) { if (M == ActiveSlash) { FinishSlash(bInterrupted); } }

void ADVKKnight::OnSlashWatchdog()
{
	UE_LOG(LogDVK, Error, TEXT("Montage khong bao ket thuc, tra dieu khien bang dong ho du phong"));
	FinishSlash(true);
}
```

**Lưu tùy chỉnh** (`DVKKnight.cpp`). Kẹp giá trị khi đọc vì người chơi có thể sửa tay tệp ini:

```cpp
void ADVKKnight::LoadOptions()
{
	if (!GConfig || FParse::Param(FCommandLine::Get(), TEXT("DVKTest"))) { return; } // máy thử luôn dùng mặc định
	GConfig->GetFloat(TEXT("DVK"), TEXT("MouseScale"), MouseScale, GGameUserSettingsIni);
	GConfig->GetBool(TEXT("DVK"), TEXT("InvertPadY"), bInvertPadY, GGameUserSettingsIni);
	GConfig->GetBool(TEXT("DVK"), TEXT("InvertPadX"), bInvertPadX, GGameUserSettingsIni);
	MouseScale = FMath::IsFinite(MouseScale) ? FMath::Clamp(MouseScale, 0.1f, 4.f) : 1.f;
	UE_LOG(LogDVK, Display, TEXT("Tuy chinh: chuot %.0f%%, dao doc %d, dao ngang %d"), MouseScale * 100.f, bInvertPadY, bInvertPadX);
}

void ADVKKnight::SaveOptions() const
{
	UE_LOG(LogDVK, Display, TEXT("Tuy chinh doi: chuot %.0f%%, dao doc %d, dao ngang %d"), MouseScale * 100.f, bInvertPadY, bInvertPadX);
	if (!GConfig || FParse::Param(FCommandLine::Get(), TEXT("DVKTest"))) { return; }
	GConfig->SetFloat(TEXT("DVK"), TEXT("MouseScale"), MouseScale, GGameUserSettingsIni);
	GConfig->SetBool(TEXT("DVK"), TEXT("InvertPadY"), bInvertPadY, GGameUserSettingsIni);
	GConfig->SetBool(TEXT("DVK"), TEXT("InvertPadX"), bInvertPadX, GGameUserSettingsIni);
	GConfig->Flush(false, GGameUserSettingsIni);
}
```

**Bảng phím tự đổi theo thiết bị vừa dùng** (`DVKLegend.cpp`; gắn vào màn hình bằng `AddViewportWidgetContent(SAssignNew(Legend, SDVKLegend).Player(PC), 10)`):

```cpp
bool SDVKLegend::IsPad() const
{
	const UInputDeviceSubsystem* Sub = UInputDeviceSubsystem::Get();
	return Sub && Player.IsValid() && Sub->GetMostRecentlyUsedHardwareDevice(Player->GetPlatformUserId()).PrimaryDeviceType == EHardwareDevicePrimaryType::Gamepad;
}
```

Đặt `EVisibility::HitTestInvisible` để widget không nuốt chuột. Gỡ widget trong `EndPlay`.

**Máy thử bấm phím** (`DVKTestDriver.cpp`):

```cpp
void ADVKTestDriver::Key(const FKey& K, bool bDown)
{
	// Nhớ trạng thái mong muốn: IsInputKeyDown chỉ cập nhật ở khung sau nên nhả rồi bấm trong cùng khung sẽ bị bỏ sót.
	TPair<bool, uint64>& W = Want.FindOrAdd(K);
	const bool bFlushed = bDown && W.Key && !IsDown(K) && GFrameCounter > W.Value + 3; // cửa sổ mất tiêu điểm làm nhả phím
	if (W.Key == bDown && !bFlushed) { return; }
	W = TPair<bool, uint64>(bDown, GFrameCounter);
	PC->InputKey(FInputKeyEventArgs(nullptr, FInputDeviceId::CreateFromInternalId(0), K, bDown ? IE_Pressed : IE_Released, FPlatformTime::Cycles64()));
}
```

Trục tay cầm dùng bản `FInputKeyEventArgs(nullptr, id, K, V, DeltaSeconds, 1, Cycles64())`, gọi mỗi khung.

## Máy thử: cách dựng

- Một `AActor` do GameMode sinh ra khi có `-DVKTest`, bọc `#if !UE_BUILD_SHIPPING`. `TickGroup = TG_PostUpdateWork` để đọc tư thế đã tính xong của khung này.
- Hàng đợi bước, mỗi bước gồm tên, hàm vào, hàm chạy trả `true` khi xong. Hai đồng hồ: `StepReal` (giờ thật, cho nhịp bấm) và `StepGame` (giờ game, cho đi tuyến khi tăng tốc).
- `-DVKFast` đặt time dilation 6 khi đi tuyến. Nhanh nhưng khung dài, nên không thay được lượt tốc độ thật.
- Đi tuyến: xoay camera về mốc kế, giữ W. Hai giây không tiến thêm 10 cm là kẹt, đi vòng ±70 độ. Quá 5 lần thì dịch chuyển và ghi `THAT BAI`. Bán kính tới mốc 120 cm.
- Kết thúc bằng cách bấm Esc như người chơi. Quá 3 s chưa thoát thì ghi lỗi và `RequestExit`.
- Các chế độ: `all, route, slash, shots, char, walls, anim, cay, clip, am, dash, fx, doan` (một đoạn, thêm `-DVKFrom -DVKTo -DVKRun`).
- **Tách lượt đo và lượt chụp.** Chụp ảnh làm khựng khung, kéo theo số trượt chân và số camera sai.
- Thử tùy chỉnh thì không dùng `-DVKTest` (nó cố ý bỏ qua tùy chỉnh). Bơm bằng lệnh console `Input.+key <phím> [giá trị]` và `Input.-key <phím>` của Enhanced Input, hẹn theo khung qua `-csvExecCmds` (`pipeline/dong_goi/thu_tuy_chinh.py`).

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Blueprint cho nhân vật và input | thiết kế gốc của đề bài | Python không dựng được graph, không xem được diff | khi có người ngồi trong editor |
| `USpringArmComponent` nguyên bản | camera bật 205 cm trong một khung khi ra khỏi gốc cây | nhìn giật | cảnh trống, không vật cản |
| Vào clip nhảy từ giữa phần lấy đà khi đang chạy | mũi chân chìm 9,3–11 cm | trộn dáng chạy với dáng nhún | không nên |
| Chỉ hạ camera khi hông thấp (không đón trước) | nhân vật tụt khỏi khung lúc quỳ ở chém mạnh | camera tới muộn | động tác hạ chậm |
| Nối clip chống kiếm sang vòng lặp lúc còn 0,05 s | khựng thấy rõ | trộn quá ngắn; đổi thành còn 0,25 s, trộn 0,25 s | không nên |
| Đếm nhát chém bằng mọi montage phát ra | giữ chuột báo 2 nhát | đếm nhầm clip dừng bước | chỉ đếm montage của đòn |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Kẹt điều khiển sau một đòn (phòng trước, chưa gặp ở bản cuối) | cờ khóa chỉ mở bằng end delegate của montage | timer dự phòng, so `M == ActiveSlash` trước khi mở khóa |
| Máy thử nhả rồi bấm trong cùng khung, phím bị mất | `IsInputKeyDown` chỉ cập nhật ở khung sau | nhớ trạng thái mong muốn trong máy thử |
| Đang thử thì nhân vật dừng | cửa sổ mất tiêu điểm, engine nhả mọi phím | quá 3 khung mà phím vẫn nhả thì bấm lại |
| Dừng bước bật thêm một bước | phát clip dừng cả khi mới đi chưa đủ đà | chỉ phát khi đã đi quá 0,35 s |
| Tóc biến mất khi nhân vật cúi | mesh theo LeaderPose giữ khung bao lúc đứng vì thân không có Physics Asset | `GetMesh()->bComponentUseFixedSkelBounds = true` |
| Kiếm to gấp 100 | xương FBX từ Blender có thể mang scale 100 | gắn bằng `SnapToTargetNotIncludingScale`, rồi `SetWorldScale3D(1)` |
| Tiếng Việt trong Slate thành ký tự lạ | trình biên dịch đọc nguồn theo mã trang hệ thống **(kiến thức chung)** | lưu tệp `.cpp` UTF-8 có BOM |
| Nhân vật thiếu mesh ở bản đóng gói | nạp bằng chuỗi `LoadObject`, map không tham chiếu | thêm `DirectoriesToAlwaysCook`, xem [ue-dong-goi](ue-dong-goi.md) |
| W lệch 4–6 độ so với camera | đo ngay sau khi xoay, thân chưa quay xong | chờ rồi đo; đo lại đúng: camera 120, đi 120,0 |
| Notify bước chân trong clip đi không phát | node trộn C++ tự tính tư thế, không chạy notify | đếm bước theo pha của chu kỳ |
| Biên dịch hỏng vì không ghi được DLL | cửa sổ game chạy từ editor đang giữ DLL | chờ người dùng đóng, hoặc biên dịch ở dự án tạm, xem [dieu-phoi-nhieu-agent](dieu-phoi-nhieu-agent.md) |
| Hình vẽ chậm một khung so với kiếm | vẽ trong Tick, trước khi tư thế khung này xong | gắn vào `FWorldDelegates::OnWorldPostActorTick` |
| Lớp thường giữ UObject bị dọn rác | không khai với bộ dọn rác | kế thừa `FGCObject`, thêm vào `AddReferencedObjects` |

## Cổng kiểm

Số đạt là số đo trên bản editor `-game`, trừ khi ghi khác.

| Phép thử | Ngưỡng | Đã đo | Bẫy của chính phép đo |
|---|---|---|---|
| Hướng đi theo camera | sai < 1 độ | 30,0 và 120,0 | chờ thân quay xong |
| Chém đứng, chém khi đi | số nhát = số lần bấm | 10/10 và 10/10, không kẹt cờ | chỉ đếm đòn chém |
| Giữ chuột 3 s | 1 nhát | 1 phát, 1 kết thúc | như trên |
| Ngắt giữa đòn; thiếu montage | vẫn đi tiếp | đi 212 cm; đi 170 cm | |
| Chuỗi đòn | 1-2-3-4 rồi về 1 (bộ cũ: 5 đòn) | đúng khi đứng và khi chạy, trong editor. Bản đóng gói mới đo với bộ 5 đòn | |
| Lướt 8 hướng | đúng hướng, mỗi lần bấm một lượt | sai hướng 0,0 độ, 272–322 cm, không kẹt khóa | cần đẩy ở hướng tròn 45 độ; góc lẻ chưa đo |
| Camera ở gốc cây | dãn ≤ khoảng 30 cm/khung ở 30 fps | 27,5 và 30,2 | số 41–90 từng thấy là do khựng khi chụp ảnh |
| Camera lúc quỳ | vận tốc đổi êm | đổi tối đa 0,25 cm/khung, hạ 92 cm, bản đóng gói 0104 | phải có khung dài nhất nhỏ (12–14 ms) |
| Nhảy khi chạy | chân chìm < 3 cm | tối đa 0,04 cm trên 12 cú (trước 9,33) | đo xương, không đo capsule |
| Đi hết tuyến, tốc độ thật | kẹt 0, rơi 0 | 359,9 m, kẹt 0, chân lệch −6 đến +2 cm | lượt nhanh 6 lần không thay được |
| Tường biển vô hình | không lọt | 5 hướng, mỗi hướng 20 s, dừng sau 16,7–27,3 m | tường phải bỏ kênh Camera |
| Esc | thoát sạch | log có `LogExit: Exiting` | |

## Chưa giải quyết

- Phím chỉnh tốc độ chuột, đảo camera và việc nhớ cài đặt đã được người chơi bấm thật trên bản gói 0127: log ghi đủ từng lần đổi và ini lưu đúng. Chưa kiểm việc đọc lại ở lần mở sau; `thu_tuy_chinh.sh` có sẵn nhưng chưa chạy.
- Tay cầm mới được thử bằng phím giả lập; bản cuối chưa có người cầm tay cầm thật xác nhận.
- Trước lần sửa camera cuối còn 3/47 khung nhìn từ sau cắt mất chân lúc quỳ. Sau sửa chỉ đo độ êm, chưa đo lại khung hình.
- Lượt đi ngược tuyến ở tốc độ thật, sau khi thêm va chạm rễ cây, chưa chạy.

## Bài học từ làng chợ cháy (31-12-2026)
- **Mini map không cần UMG hay render target.** `DVKMiniMap.cpp`: một `UWorldSubsystem` gắn một `SLeafWidget`; `OnPaint` vẽ quạt tam giác bằng `MakeCustomVerts`, tính UV từ tọa độ thế giới nên xoay theo camera không tốn thêm lượt vẽ cảnh. Ảnh nền do `pipeline/lang/ban_do.py` vẽ từ đúng dữ liệu bố trí.
- Đặt tính năng phụ trong subsystem riêng thì không phải sửa `DVKKnight`, tránh đụng phiên khác đang sửa tệp đó.
- `HighResShot` không chụp giao diện. Muốn thấy HUD thì dùng `Shot showui`.
- **Bước chân theo mặt đang đứng:** bật `bReturnFaceIndex`, gọi `GetMaterialFromCollisionFaceIndex`. Lưới không có va chạm, như lớp đá lát phủ trên đất, thì tia không thấy; phải có bảng điểm riêng.
- **Động vật bám mặt:** đặt đường đi theo khối thô rồi thay nhà chi tiết làm chuột nhô lên đồ vật và rơi 27 cm. Tia hạ xuống phải từ chối mặt cao hơn đường đi quá 8 cm.
- Bài đi thử nên đếm cả lỗi của động vật (xuyên tường, hở sàn), không chỉ của người chơi.

## Bài học từ lâu đài đổ nát (01-01-2027)

- **Đổi chế độ nhân vật giữa trận: thay cả nhân vật, đừng tháo lắp từng phần.** Phím P tạo nhân vật mới bằng `SpawnActorDeferred`, đặt chế độ, `Possess`, rồi hủy nhân vật cũ (`SwapMode` trong `DVKKnight.cpp`). Mọi thứ khởi tạo theo đúng đường lúc mở game nên không sót trạng thái cũ. Phải tự lo năm việc:
  - Làm ở khung sau (`SetTimerForNextTick`), vì phím đang được chính nhân vật cũ xử lý.
  - Gỡ `InputMappingContext` cũ, nếu không phím cũ vẫn nuốt phím mới.
  - Đặt `bIgnoreAllPressedKeysUntilRelease = false`, nếu không người đang giữ W phải nhả ra bấm lại.
  - Trả lại góc nhìn sau `Possess`, vì lệnh này xoay camera về hướng nhân vật.
  - Dọn vật phụ do chế độ cũ sinh ra (bù nhìn, giao diện) khi bị hủy.
- **Phím soát map** (V: chạy 3 hoặc 6 lần) đặt trong `#if !UE_BUILD_SHIPPING`. Nhân cả gia tốc và lực hãm, không chỉ tốc độ tối đa.
- **Bài thử bấm phím thật** (`-DVKMode=doi`) kiểm được cả việc gán phím; bật tính năng bằng cờ dòng lệnh thì không.

## Nguồn

- Mã: `<UE>\Source\DaoVongKiem\` gồm `DVKKnight.cpp`, `DVKKnight.h`, `DVKKnightSetup.h`, `DVKSpringArm.h`, `DVKLegend.cpp`, `DVKTestDriver.cpp`, `DVKGameMode.cpp`, `DVKWorldActors.cpp`, `DVKDash.cpp`, `DVKHeavyFX.cpp`.
- Báo cáo: `kit/reports/A14/01/report.md`, `A15\03\report.md`, `A16\03\report.md`, `A23\01\may_quay.txt`, `A23\01\kiem_dieu_khien.txt`.
- Script thử: `pipeline/dong_goi/thu_tuy_chinh.py`, `kiem_may_quay.py`, `pipeline/ue_final/ue_canh.sh`.
