// Lướt né 8 hướng (video mẫu: Videos/dash.mp4). Người luôn nhìn theo camera, clip AS_Dash_* lo tư thế, capsule chạy theo DVKDashTable.inl.
#include "DVKKnight.h"
#include "DVKAnimInstance.h"
#include "DVKTestDriver.h"
#include "DaoVongKiem.h"
#include "Animation/AnimMontage.h"
#include "Animation/AnimSequence.h"
#include "Camera/CameraComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "DVKSpringArm.h"
#include "Engine/World.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "Sound/SoundBase.h"
#include "DVKDashTable.inl"

namespace
{
	// Giây trong clip: bấm lướt tiếp hoặc chém nối từ DashChain, đẩy cần thì đi luôn từ DashLeave, chạm đất ở DashLand.
	constexpr float DashChain = 0.43f, DashLeave = 0.50f, DashLand = 0.32f, DashBuffer = 0.30f;
	const TCHAR* SoundNames[] = { TEXT("SFX_Vay_01"), TEXT("SFX_Vay_02"), TEXT("SFX_Vay_03"), TEXT("SFX_Kiem_VutNhe_01"), TEXT("SFX_Kiem_VutNhe_02"), TEXT("SFX_Kiem_VutNhe_03"), TEXT("SFX_ChamDat_01"), TEXT("SFX_ChamDat_02") };
}

void ADVKKnight::LoadDash()
{
	if (bSpear)
	{
		// Bốn clip né đặt vào ô 0, 2, 4, 6; TryDash chỉ dùng bốn ô này.
		if (Setup->SpearDash.Num() != 4) { return; }
		for (int32 I = 0; I < 8; ++I) { DashMoves.Add(Setup->SpearDash[I / 2]); }
		for (const TCHAR* N : SoundNames) { DashSounds.Add(LoadObject<USoundBase>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Audio/%s.%s"), N, N), nullptr, LOAD_NoWarn | LOAD_Quiet)); }
		UE_LOG(LogDVK, Display, TEXT("Ne cam giao: du 4 huong"));
		return;
	}
	for (int32 I = 0; I < 8; ++I)
	{
		FDVKMove& M = DashMoves.AddDefaulted_GetRef();
		M.Clip = LoadObject<UAnimSequence>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Anim/%s.%s"), DashNames[I], DashNames[I]), nullptr, LOAD_NoWarn | LOAD_Quiet);
		M.Speed.Append(DashSpeed[I], UE_ARRAY_COUNT(DashSpeed[I]));
		M.BlendIn = 0.06f;
		M.BlendOut = 0.12f;
		if (!M.Clip) { UE_LOG(LogDVK, Warning, TEXT("Thieu %s, tat luot"), DashNames[I]); DashMoves.Reset(); return; }
	}
	for (const TCHAR* N : SoundNames) { DashSounds.Add(LoadObject<USoundBase>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Audio/%s.%s"), N, N), nullptr, LOAD_NoWarn | LOAD_Quiet)); }
	UE_LOG(LogDVK, Display, TEXT("Luot ne: du 8 huong"));
}

// Chỉ ghi nhớ; Tick xử lý sau khi mọi phím của khung này đã đọc xong, nên bấm hướng và lướt cùng lúc vẫn đúng hướng.
void ADVKKnight::OnDash() { DashWant = GetWorld()->GetTimeSeconds(); }

bool ADVKKnight::TryDash()
{
	const double Now = GetWorld()->GetTimeSeconds();
	UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(GetMesh()->GetAnimInstance());
	if (Now - DashWant > DashBuffer || DashMoves.Num() != 8 || !AI || !Controller || !GetCharacterMovement()->IsMovingOnGround()) { return false; }
	if (bSlashing)
	{
		const float T = ActiveSlash ? AI->Montage_GetPosition(ActiveSlash) : 0.f;
		if (!Drive || !((DashIdx >= 0 && T > (bSpear ? ChainAt(*Drive) : DashChain)) || (ComboIdx >= 0 && T > ChainAt(*Drive)))) { return false; }
		FinishSlash(false);
	}
	DashWant = -1.0;
	if (AI->Upper) { AI->FadeUpper(0.08f); }
	int32 Idx = 0;
	float Face = GetActorRotation().Yaw;
	if (Now - WishTime < 0.12 && !WishDir.IsNearlyZero())
	{
		// Chia 8 hướng so với camera; phần lẻ của cần gạt bù bằng cách xoay người, tối đa 22,5 độ.
		const float Wish = WishDir.Rotation().Yaw, Cam = Controller->GetControlRotation().Yaw;
		const int32 Step = FMath::RoundToInt(FRotator::NormalizeAxis(Wish - Cam) / 45.f);
		Idx = (Step + 8) % 8;
		Face = Wish - Step * 45.f;
		if (bSpear)
		{
			// Chéo tới dùng né tới, chéo lui dùng né lui; người xoay cho đúng hướng đẩy.
			const int32 Q4 = Step == 0 || FMath::Abs(Step) == 1 ? 0 : FMath::Abs(Step) >= 3 ? 2 : Step > 0 ? 1 : 3;
			Idx = Q4 * 2;
			Face = Wish - Q4 * 90.f;
		}
	}
	if (!PlayMove(DashMoves[Idx], 0.f, true)) { return false; }
	DashIdx = Idx;
	bDashSlash = bDashLanded = false;
	FaceTarget = FRotator(0.f, Face, 0.f);
	DriveDir = FRotator(0.f, bSpear ? Face : Face + Idx * 45.f, 0.f).Vector(); // giáo: quãng đi hai chiều nằm sẵn trong Path
	Arm->CameraLagMaxDistance = 100.f;
	++DashStarts;
	DashSound(FMath::RandRange(0, 2), 1.f);
	DashSound(FMath::RandRange(3, 5), 0.45f);
	return true;
}

bool ADVKKnight::TickDash(float DeltaSeconds, float T)
{
	SetActorRotation(FMath::RInterpConstantTo(GetActorRotation(), FaceTarget, DeltaSeconds, 1080.f));
	Camera->SetFieldOfView(75.f + 6.f * FMath::Sin(PI * FMath::Clamp(T / DashChain, 0.f, 1.f)));
	if (!bDashLanded && T >= DashLand)
	{
		bDashLanded = true;
		DashSound(FMath::RandRange(6, 7), 0.5f);
		if (APlayerController* PC = Cast<APlayerController>(Controller)) { PC->PlayDynamicForceFeedback(0.3f, 0.1f, true, true, true, true); }
	}
	if (bDashSlash && T >= (bSpear && Drive ? ChainAt(*Drive) : DashChain))
	{
		FinishSlash(false);
		OnSlash();
		return true;
	}
	return false;
}

bool ADVKKnight::LeaveDash()
{
	UAnimInstance* AI = GetMesh()->GetAnimInstance();
	if (DashIdx < 0 || bDashSlash || !AI || !ActiveSlash || AI->Montage_GetPosition(ActiveSlash) < (bSpear && Drive ? ChainAt(*Drive) + 0.05f : DashLeave)) { return false; }
	AI->Montage_Stop(0.2f, ActiveSlash);
	FinishSlash(false);
	GetCharacterMovement()->Velocity = WishDir * FMath::Min(GetCharacterMovement()->MaxWalkSpeed, 200.f); // đứng dậy là bước đi ngay, không khựng về 0
	return true;
}

void ADVKKnight::EndDash()
{
	if (DashIdx < 0) { return; }
	DashIdx = -1;
	bDashSlash = false;
	Arm->CameraLagMaxDistance = 40.f;
	Camera->SetFieldOfView(75.f);
}

void ADVKKnight::DashSound(int32 I, float Volume) const
{
	if (DashSounds.IsValidIndex(I) && DashSounds[I]) { UGameplayStatics::PlaySoundAtLocation(this, DashSounds[I], GetActorLocation() - FVector(0, 0, I >= 6 ? 90.f : 0.f), Volume, FMath::FRandRange(0.95f, 1.05f)); }
}

/** -DVKMode=dash: 8 hướng, rồi lướt khi đang chạy, lướt liền hai cái, lướt nối chém, chém nối lướt. */
void ADVKTestDriver::AddDashTests()
{
	static const FKey Dirs[8][2] = { { EKeys::W, EKeys::W }, { EKeys::W, EKeys::D }, { EKeys::D, EKeys::D }, { EKeys::S, EKeys::D }, { EKeys::S, EKeys::S }, { EKeys::S, EKeys::A }, { EKeys::A, EKeys::A }, { EKeys::W, EKeys::A } };
	auto Up = [this] { for (const FKey& K : { EKeys::W, EKeys::A, EKeys::S, EKeys::D, EKeys::Q, EKeys::LeftShift, EKeys::LeftMouseButton }) { Key(K, false); } };
	float View = 0.f; FParse::Value(FCommandLine::Get(), TEXT("DVKYaw="), View);
	// Quay máy một vòng quanh dáng đứng, rồi đi và chạy: đo hai tay cách trục hông bao nhiêu.
	auto Tay = [this](const TCHAR* Ten)
	{
		const USkeletalMeshComponent* M = Knight->GetMesh();
		const FVector H = M->GetSocketLocation(TEXT("pelvis")), R = Knight->GetActorRightVector();
		Out(FString::Printf(TEXT("TAY %s: phai cach hong %.0f cm, trai %.0f cm, mui kiem cao %.0f cm"), Ten, (M->GetSocketLocation(TEXT("hand_r")) - H) | R, (H - M->GetSocketLocation(TEXT("hand_l"))) | R, Knight->GetSword()->GetComponentTransform().TransformPosition(FVector(0, 0, 127.f)).Z - Feet()));
	};
	Add(TEXT("dung"), [this] { Knight->SetActorRotation(FRotator::ZeroRotator); }, [this, Tay] { PC->SetControlRotation(FRotator(-6.f, 120.f * StepGame, 0)); if (StepGame < 3.f) { return false; } Tay(TEXT("dung")); return true; });
	Add(TEXT("di"), [this] { PC->SetControlRotation(FRotator(-10.f, 0.f, 0)); Key(EKeys::W, true); }, [this, Tay, Up] { if (StepGame < 1.5f) { return false; } Tay(TEXT("di")); return true; });
	Add(TEXT("chay"), [this] { Key(EKeys::LeftShift, true); }, [this, Tay, Up] { if (StepGame < 1.5f) { return false; } Tay(TEXT("chay")); Up(); return true; });
	for (int32 I = 0; I < 8; ++I)
	{
		Add(FString::Printf(TEXT("dash nhin %d"), I), [this, View] { Knight->SetActorRotation(FRotator(0, -View, 0)); PC->SetControlRotation(FRotator(-10.f, 0.f, 0)); BallMin = 1e9f; }, [this] { return StepGame > 0.5; });
		Add(FString::Printf(TEXT("dash %d"), I), [this] { Slot0 = Knight->GetActorLocation(); S0 = Knight->DashStarts; TipLow = 1e9f; }, [this, I, Up]
		{
			const bool bOn = StepGame < 0.1;
			if (bOn) { Key(Dirs[I][0], true); Key(Dirs[I][1], true); Key(EKeys::Q, true); } else { Up(); }
			const FTransform X = Knight->GetSword()->GetComponentTransform();
			TipLow = FMath::Min(TipLow, FMath::Min(X.TransformPosition(FVector(0, 0, 127.f)).Z, X.GetLocation().Z) - Feet());
			for (const TCHAR* B : { TEXT("ball_l"), TEXT("ball_r") }) { BallMin = FMath::Min(BallMin, Knight->GetMesh()->GetSocketLocation(B).Z - Feet()); }
			if (StepGame < 1.15) { return false; }
			const FVector D = Knight->GetActorLocation() - Slot0;
			Out(FString::Printf(TEXT("DASH %d: bat dau %d, di %.0f cm, huong %.1f (can %d), mat nhin %.1f, mui kiem thap nhat %.1f, mui chan thap nhat %.1f, khoa %d"), I, Knight->DashStarts - S0, D.Size2D(), D.Rotation().Yaw, I <= 4 ? I * 45 : I * 45 - 360,
				Knight->GetActorRotation().Yaw, TipLow, BallMin, Knight->IsSlashing() ? 1 : 0));
			return true;
		});
	}
	Add(TEXT("dash khi chay"), [this] { S0 = Knight->DashStarts; Slot0 = Knight->GetActorLocation(); SwordRange = 0.f; }, [this, Up]
	{
		Key(EKeys::W, true); Key(EKeys::LeftShift, true); Key(EKeys::Q, StepGame > 1.2 && StepGame < 1.3);
		if (StepGame < 2.3) { SwordRange = StepGame > 1.9 ? Knight->GetVelocity().Size2D() : 0.f; return false; }
		Up(); Out(FString::Printf(TEXT("DASH khi chay: bat dau %d, chay lai %.0f cm/s o 1,1 s sau khi bam"), Knight->DashStarts - S0, SwordRange));
		return true;
	});
	AddWait(0.8f);
	Add(TEXT("dash hai lan"), [this] { S0 = Knight->DashStarts; }, [this, Up]
	{
		Key(EKeys::A, StepGame < 0.7); Key(EKeys::Q, StepGame < 0.08 || (StepGame > 0.3 && StepGame < 0.4));
		if (StepGame < 1.7) { return false; }
		Up(); Out(FString::Printf(TEXT("DASH lien tiep: bat dau %d (can 2), khoa %d"), Knight->DashStarts - S0, Knight->IsSlashing() ? 1 : 0)); return true;
	});
	Add(TEXT("dash noi chem"), [this] { S0 = Knight->DashStarts; E0 = Knight->SlashStarts; }, [this, Up]
	{
		Key(EKeys::D, StepGame < 0.1); Key(EKeys::Q, StepGame < 0.08); Key(EKeys::LeftMouseButton, StepGame > 0.2 && StepGame < 0.3);
		if (StepGame < 2.4) { return false; }
		Up(); Out(FString::Printf(TEXT("DASH noi chem: luot %d (can 1), don %d (can 1), khoa %d"), Knight->DashStarts - S0, Knight->SlashStarts - E0, Knight->IsSlashing() ? 1 : 0)); return true;
	});
	Add(TEXT("chem noi dash"), [this] { S0 = Knight->DashStarts; E0 = Knight->SlashStarts; }, [this, Up]
	{
		Key(EKeys::LeftMouseButton, StepGame < 0.08); Key(EKeys::S, StepGame > 0.4 && StepGame < 0.8); Key(EKeys::Q, StepGame > 0.4 && StepGame < 0.5);
		if (StepGame < 2.2) { return false; }
		Up(); Out(FString::Printf(TEXT("CHEM noi dash: don %d (can 1), luot %d (can 1), khoa %d"), Knight->SlashStarts - E0, Knight->DashStarts - S0, Knight->IsSlashing() ? 1 : 0)); return true;
	});
}

/** -DVKMode=giao: bấm phím thật cho bộ cầm giáo, ghi quãng đi và độ hở tay với cán. */
void ADVKTestDriver::AddSpearTests()
{
	float View = 0.f; FParse::Value(FCommandLine::Get(), TEXT("DVKYaw="), View);
	struct FBuoc { const TCHAR* Ten; float Dai; TArray<TTuple<FKey, float, float>> Phim; };
	const FKey L = EKeys::LeftMouseButton, R = EKeys::RightMouseButton;
	const TArray<FBuoc> Bs = {
		{ TEXT("thu the"), 1.0f, {} },
		{ TEXT("ba don roi don manh"), 6.0f, { { L, 0.f, .08f }, { L, .4f, .5f }, { L, 1.1f, 1.2f }, { R, 1.7f, 1.8f } } },
		{ TEXT("don 1 roi thoi"), 1.8f, { { L, 0.f, .08f } } },
		{ TEXT("don manh tu thu the"), 3.0f, { { R, 0.f, .08f } } },
		{ TEXT("di"), 2.0f, { { EKeys::W, 0.f, 2.f } } },
		{ TEXT("chay"), 2.0f, { { EKeys::W, 0.f, 2.f }, { EKeys::LeftShift, 0.f, 2.f } } },
		{ TEXT("dung"), 0.8f, {} },
		{ TEXT("ne toi"), 1.7f, { { EKeys::W, 0.f, .1f }, { EKeys::Q, 0.f, .1f } } },
		{ TEXT("ne phai"), 1.5f, { { EKeys::D, 0.f, .1f }, { EKeys::Q, 0.f, .1f } } },
		{ TEXT("ne lui"), 2.4f, { { EKeys::S, 0.f, .1f }, { EKeys::Q, 0.f, .1f } } },
		{ TEXT("ne trai"), 1.5f, { { EKeys::A, 0.f, .1f }, { EKeys::Q, 0.f, .1f } } },
		{ TEXT("cam giao"), 3.0f, { { EKeys::F, 0.f, .1f } } },
		{ TEXT("nhac giao"), 3.5f, { { EKeys::F, 0.f, .1f } } },
	};
	Add(TEXT("dat"), [this, View] { Knight->SetActorRotation(FRotator(0, 0, 0)); PC->SetControlRotation(FRotator(-10.f, View, 0)); }, [this] { return StepGame > 0.5; });
	for (const FBuoc& B : Bs)
	{
		Add(B.Ten, [this, B] { Slot0 = Knight->GetActorLocation(); S0 = Knight->SlashStarts; E0 = Knight->DashStarts; BallMin = 1e9f; TipLow = 1e9f; UE_LOG(LogDVK, Display, TEXT("GIAO bat dau %s khung %llu"), B.Ten, GFrameCounter); }, [this, B]
		{
			TMap<FKey, bool> K; for (const auto& P : B.Phim) { K.FindOrAdd(P.Get<0>()) |= StepGame >= P.Get<1>() && StepGame < P.Get<2>(); }
			for (const auto& P : K) { Key(P.Key, P.Value); }
			for (const TCHAR* N : { TEXT("ball_l"), TEXT("ball_r") }) { BallMin = FMath::Min(BallMin, Knight->GetMesh()->GetSocketLocation(N).Z - Feet()); }
			if (StepGame < B.Dai) { return false; }
			for (const auto& P : K) { Key(P.Key, false); }
			const FVector D = Knight->GetActorLocation() - Slot0;
			Out(FString::Printf(TEXT("GIAO %s: don %d, ne %d, di truoc %.0f phai %.0f cm, mui chan thap nhat %.1f, mat nhin %.0f, khoa %d"), B.Ten, Knight->SlashStarts - S0, Knight->DashStarts - E0, D.X, D.Y, BallMin, Knight->GetActorRotation().Yaw, Knight->IsSlashing() ? 1 : 0));
			return true;
		});
	}
}
