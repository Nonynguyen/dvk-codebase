#include "DVKHeavyFX.h"
#include "DVKBladePath.h"
#include "DVKWeaponFX.h"
#include "DVKKnight.h"
#include "DVKAnimInstance.h"
#include "DVKKnightSetup.h"
#include "DaoVongKiem.h"
#include "Animation/AnimInstance.h"
#include "Animation/AnimMontage.h"
#include "Animation/AnimSequence.h"
#include "Animation/Skeleton.h"
#include "Camera/CameraComponent.h"
#include "Camera/PlayerCameraManager.h"
#include "Components/AudioComponent.h"
#include "Components/CapsuleComponent.h"
#include "Components/PointLightComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "HAL/IConsoleManager.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Misc/CommandLine.h"
#include "Misc/Crc.h"
#include "Misc/Parse.h"
#include "ProceduralMeshComponent.h"
#include "Sound/SoundBase.h"

namespace
{
	/** Nhịp đòn ở khung F: nén trước cú vung, vung nhanh, giữ dáng cuối. */
	float LightBeat(const FDVKStrike& S, float T)
	{
		const float F = T * 30.f; const FDVKBeat& B = S.Beat;
		return F < S.Cut - B.WindFrom ? 1.12f : F < S.Cut - B.WindTo ? B.Wind : F < S.End ? B.Swing : F < S.End + B.HoldFor ? B.HoldRate : 1.f;
	}
	/** Số giây thật từ khung F tới khung To, theo đúng nhịp đòn. */
	float ToFrame(const FDVKStrike& S, float F, float To, float Play)
	{
		float T = 0.f;
		for (constexpr float Step = 0.25f; F < To; F += Step) { T += Step / (30.f * FMath::Max(0.05f, Play * LightBeat(S, F / 30.f))); }
		return T;
	}
	TAutoConsoleVariable<int32> CVarOn(TEXT("dvk.HeavyFX"), 1, TEXT("Hiệu ứng chém mạnh: 0 tắt, 1 bật"));
	TAutoConsoleVariable<int32> CVarLua(TEXT("dvk.Lua"), 1, TEXT("Đòn thường: 1 lửa kiểu 7, kiếm nung và aura; 0 hiệu ứng cũ"));
	TAutoConsoleVariable<int32> CVarBeat(TEXT("dvk.HeavyFX.Timing"), 1, TEXT("Nhịp đòn mới: 0 giữ nhịp gốc của clip"));
	TAutoConsoleVariable<float> CVarShake(TEXT("dvk.HeavyFX.Shake"), 1.45f, TEXT("Độ rung camera"));
	TAutoConsoleVariable<float> CVarTieng(TEXT("dvk.Lua.Tieng"), 1.f, TEXT("Âm lượng tiếng kiếm lửa"));
	TAutoConsoleVariable<float> CVarVol(TEXT("dvk.HeavyFX.Volume"), 1.f, TEXT("Âm lượng lớp FX"));
}

bool FDVKHeavyFX::Bam() { static const bool b = FParse::Param(FCommandLine::Get(), TEXT("DVKFXBam")); return b; }
bool FDVKHeavyFX::UseBeat() { return CVarBeat.GetValueOnGameThread() != 0; }

TSharedPtr<FDVKHeavyFX> FDVKHeavyFX::Make(ADVKKnight* InKnight, const FDVKWeaponFX& InWeapon)
{
	if (FParse::Param(FCommandLine::Get(), TEXT("DVKKhongFX"))) { return nullptr; }
	return MakeShareable(new FDVKHeavyFX(InKnight, InWeapon));
}

FDVKHeavyFX::FDVKHeavyFX(ADVKKnight* InKnight, const FDVKWeaponFX& InWeapon) : K(InKnight), Weapon(InWeapon)
{
	for (const TCHAR* N : { TEXT("M_FX_Sang"), TEXT("M_FX_Toi"), TEXT("M_FX_Net"), TEXT("M_FX_Gio"), TEXT("M_FX_Lua"), TEXT("M_FX_Net_Tron"), TEXT("M_FX_Gio_Tron") }) { Mats.Add(LoadObject<UMaterialInterface>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/FX/%s.%s"), N, N))); }
	if (UMaterialInterface* M = LoadObject<UMaterialInterface>(nullptr, TEXT("/Game/DVK/V2/FX/M_FX_Ruc.M_FX_Ruc"))) { Glow = UMaterialInstanceDynamic::Create(M, K); }
	int32 Loaded = 0;
	for (const TArray<FDVKSoundFile>* L : { &Weapon.Sounds, &Weapon.Element.Sounds }) { for (const FDVKSoundFile& F : *L) { if (USoundBase* S = LoadObject<USoundBase>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/FX/Audio/%s.%s"), F.File, F.File))) { Sounds.FindOrAdd(F.Group).Add(S); ++Loaded; } } }

	Mesh = NewObject<UProceduralMeshComponent>(K, TEXT("HeavyFX"));
	Mesh->SetUsingAbsoluteLocation(true); Mesh->SetUsingAbsoluteRotation(true); Mesh->SetUsingAbsoluteScale(true);
	Mesh->SetupAttachment(K->GetRootComponent());
	Mesh->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	Mesh->SetBoundsScale(6.f); // khung bao lớn sẵn, nếu không vài khung đầu của nét bị loại vì che khuất
	Mesh->SetCastShadow(false);
	Mesh->bAffectDynamicIndirectLighting = false;
	Mesh->RegisterComponent();
	// Vẽ sẵn một tam giác bằng không cho từng vật liệu để engine nạp trước; không thì cú chém đầu tiên không hiện gì.
	for (int32 S = 0; S < Mats.Num(); ++S)
	{
		FBuf B;
		B.V.Init(FVector::ZeroVector, 3); B.I = { 0, 1, 2 }; B.UV.Init(FVector2D::ZeroVector, 3); B.UW = B.UV; B.C.Init(FLinearColor(0, 0, 0, 0), 3);
		Push(S, B);
	}
	Light = NewObject<UPointLightComponent>(K, TEXT("HeavyFXLight"));
	Light->SetupAttachment(K->GetRootComponent());
	Light->SetUsingAbsoluteLocation(true);
	Light->SetCastShadows(false);
	Light->SetIntensityUnits(ELightUnits::Unitless);
	Light->SetAttenuationRadius(520.f);
	Light->SetIntensity(0.f);
	Light->RegisterComponent();
	Elem = Weapon.Element.Make(K, K->GetSword());
	Post = FWorldDelegates::OnWorldPostActorTick.AddRaw(this, &FDVKHeavyFX::Frame);
	const FBox Box = K->GetSword()->GetStaticMesh() ? K->GetSword()->GetStaticMesh()->GetBoundingBox() : FBox(ForceInit);
	UE_LOG(LogDVK, Display, TEXT("HeavyFX bat: vat lieu %d%d%d net %d%d%d, am %d/%d, kiem z %.1f..%.1f, vu khi %s, nguyen to %s"), Mats[0] ? 1 : 0, Mats[1] ? 1 : 0, Glow ? 1 : 0, Mats[2] ? 1 : 0, Mats[3] ? 1 : 0, Mats[4] ? 1 : 0, Loaded, Weapon.Sounds.Num() + Weapon.Element.Sounds.Num(), Box.Min.Z, Box.Max.Z, Weapon.Name, Weapon.Element.Name);
}

FDVKHeavyFX::~FDVKHeavyFX()
{
	FWorldDelegates::OnWorldPostActorTick.Remove(Post);
	if (IsValid(Rumble)) { Rumble->Stop(); }
	if (IsValid(FireRun)) { FireRun->Stop(); }
}

void FDVKHeavyFX::AddReferencedObjects(FReferenceCollector& C)
{
	C.AddReferencedObject(Mesh); C.AddReferencedObject(Light); C.AddReferencedObject(Glow); C.AddReferencedObject(Rumble); C.AddReferencedObject(FireRun); C.AddReferencedObject(Vu);
	C.AddReferencedObjects(Mats);
	for (auto& P : Sounds) { C.AddReferencedObjects(P.Value); }
}

UAudioComponent* FDVKHeavyFX::Sound(const TCHAR* Group, float Volume, bool bAttach, float Pitch)
{
	const auto* L = Sounds.Find(Group);
	if (!L) { return nullptr; }
	USoundBase* S = (*L)[FMath::RandHelper(L->Num())];
	const float V = Volume * CVarVol.GetValueOnGameThread(), P = Pitch * FMath::FRandRange(0.97f, 1.03f);
	if (Bam()) { UE_LOG(LogDVK, Display, TEXT("BAM tieng|%llu|%s|%s|%.5f|%.5f|%d"), GFrameCounter, Group, *S->GetName(), V, P, bAttach ? 1 : 0); }
	return bAttach ? UGameplayStatics::SpawnSoundAttached(S, K->GetSword(), NAME_None, FVector::ZeroVector, EAttachLocation::KeepRelativeOffset, false, V, P)
		: UGameplayStatics::SpawnSoundAtLocation(K, S, K->GetActorLocation(), FRotator::ZeroRotator, V, P);
}

void FDVKHeavyFX::Emit(EKind Kind, const FVector& P, const FVector& V, float Life, float Size)
{
	if (Bits.Num() < 260) { Bits.Add({ P, V, 0.f, Life, Size, FMath::FRand(), Kind }); }
}

void FDVKHeavyFX::Frame(UWorld* World, ELevelTick, float Dt)
{
	if (World != K->GetWorld() || Dt <= 0.f) { return; }
	Time += Dt;
	const UStaticMeshComponent* Sword = K->GetSword();
	if (!Sword->GetStaticMesh()) { return; }
	const double Top = Sword->GetStaticMesh()->GetBoundingBox().Max.Z;
	const FTransform& X = Sword->GetComponentTransform();
	Base = X.TransformPosition(Weapon.Root * Top); Tip = X.TransformPosition(Weapon.Tip * Top);
	Floor = K->GetActorLocation().Z - K->GetCapsuleComponent()->GetScaledCapsuleHalfHeight();
	if (const APlayerController* PC = Cast<APlayerController>(K->GetController())) { if (PC->PlayerCameraManager) { Eye = PC->PlayerCameraManager->GetCameraLocation(); } }

	static const bool bPlate = FParse::Param(FCommandLine::Get(), TEXT("DVKFXPlate"));
	if (!bSweep)
	{
		const bool bNew = CVarLua.GetValueOnGameThread() && !bPlate && Elem->IsReady(); // 0: hiệu ứng cũ
		bElem = bNew && bFireOn; bPlain = bNew && !bFireOn;
	}
	Elem->Tick(Dt, Base, Tip);
	UAnimInstance* AI = K->GetMesh()->GetAnimInstance();
	static const bool bThuManh = FParse::Param(FCommandLine::Get(), TEXT("DVKHeavyFX")); // chém mạnh còn là bản thử, chưa được duyệt bật sẵn
	const bool bHeavy = bThuManh && CVarOn.GetValueOnGameThread() && AI && K->bSlashing && K->Setup && K->Drive == &K->Setup->SlashHeavy && K->ActiveSlash;
	float LightNow = 0.f;
	bool bUpper = false;
	const FDVKStrike* L = bHeavy || !CVarOn.GetValueOnGameThread() ? nullptr : FindLight(LightNow, bUpper);
	if (L != Light1) { if (Pos >= 0.f) { EndMove(); } Light1 = L; }
	if (L)
	{
		if (Pos < 0.f || LightNow < Pos) { Pos = -0.001f; Trail.Reset(); bVu = false; }
		Power = L->Power; TrailAge = 0.17f;
		const float F = LightNow * 30.f, Play = bUpper || !CVarBeat.GetValueOnGameThread() ? 1.f : K->Drive->PlayRate;
		// Tiếng vù dâng dần trước nhát chém: đỉnh nằm ở giây WhooshPeak trong tệp nên gọi sớm đúng chừng đó.
		if (bElem && !bVu && F < L->Peak && ToFrame(*L, F, L->Peak, Play) <= Weapon.Element.WhooshPeak)
		{
			bVu = true;
			Vu = Sound(*FString::Printf(TEXT("vu%d"), L->Id), CVarTieng.GetValueOnGameThread(), true);
		}
		if (bElem && F < L->Trail) { Elem->Warm(Weapon.Element.Strikes[L->Id], ToFrame(*L, F, L->Trail, Play)); }
		Sweep(Dt, F, bUpper);
		LightEvents(Pos, LightNow);
		HeatGoal = bElem || bPlain || F < L->Trail ? 0.f : F < L->End ? 0.8f * Power : FMath::Max(0.f, 0.8f * Power * (1.f - (F - L->End) / 9.f));
		Pos = LightNow;
		Rate = 1.f;
		if (!bUpper) // thân trên phủ lúc đang đi: không đổi nhịp, chân vẫn bước
		{
			Rate = CVarBeat.GetValueOnGameThread() ? LightBeat(*L, LightNow) : 1.f;
			if (Hold > 0.f) { Hold -= Dt; Rate = 0.04f; }
			AI->Montage_SetPlayRate(K->ActiveSlash, K->Drive->PlayRate * Rate);
		}
	}
	else if (bHeavy)
	{
		HeavyTick(Dt, AI);
	}
	else if (Pos >= 0.f) { EndMove(); }

	Heat = FMath::FInterpTo(Heat, HeatGoal, Dt, HeatGoal > Heat ? 14.f : 6.f);
	if (Glow)
	{
		const bool bGlow = Heat > 0.01f;
		if ((K->GetSword()->GetOverlayMaterial() != nullptr) != bGlow) { K->GetSword()->SetOverlayMaterial(bGlow ? Glow.Get() : nullptr); }
		Glow->SetScalarParameterValue(TEXT("Ruc"), Heat);
	}
	if (!L || !bSweep) { bSweep = false; StrokeAge += Dt; }
	LineAge += Dt;
	for (FSample& S : Trail) { S.Age += Dt; }
	Trail.RemoveAll([this](const FSample& S) { return S.Age > TrailAge; });
	for (FBit& B : Bits)
	{
		B.Age += Dt;
		if (B.Kind == EKind::Spark) { B.V *= FMath::Exp(-2.6f * Dt); B.V.Z -= 620.f * Dt; }
		else if (B.Kind == EKind::Ember)
		{
			const float W = Time * 2.3f + B.Seed * 40.f;
			B.V = FMath::VInterpTo(B.V, FVector(34.f * FMath::Sin(W), 34.f * FMath::Cos(W * 0.8f), 46.f + 30.f * B.Seed), Dt, 2.2f);
		}
		else { B.V *= FMath::Exp(-3.4f * Dt); }
		B.P += B.V * Dt;
		if (B.Kind == EKind::Spark && B.P.Z < Floor + 1.f) { B.P.Z = Floor + 1.f; B.V.Z = FMath::Abs(B.V.Z) * 0.3f; B.V.X *= 0.6f; B.V.Y *= 0.6f; }
	}
	Bits.RemoveAll([](const FBit& B) { return B.Age >= B.Life; });

	const float Flash = LineAge < LineLife ? FMath::Square(1.f - LineAge / LineLife) : 0.f;
	Light->SetWorldLocation(Flash > 0.02f ? LineAt + (Eye - LineAt).GetSafeNormal() * 45.f : (Base + Tip) * 0.5);
	Light->SetLightColor(FMath::Lerp(FLinearColor(1.f, 0.22f, 0.06f), FLinearColor(1.f, 0.72f, 0.5f), Flash));
	Light->SetIntensity(5.f * Heat + 55.f * Power * Flash);
	Shake(Dt);
	Draw();
	if (Bam() && (Pos >= 0.f || Heat > 0.01f || ShakeLeft > 0.f)) { UE_LOG(LogDVK, Display, TEXT("BAM nhip|%llu|%.5f|%.5f|%.5f|%.5f|%d|%.4f"), GFrameCounter, Pos, Rate, Heat, ShakeLeft, Bits.Num(), Light->Intensity); }
}

const FDVKStrike* FDVKHeavyFX::FindLight(float& Now, bool& bUpper) const
{
	const UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(K->GetMesh()->GetAnimInstance());
	const UAnimSequence* Clip = nullptr;
	if (AI && K->bSlashing && K->Drive && K->ComboIdx >= 0 && K->ActiveSlash) { Clip = K->Drive->Clip; Now = AI->Montage_GetPosition(K->ActiveSlash); }
	else if (AI && !K->bSlashing && AI->Upper) { Clip = AI->Upper; Now = AI->UpperTime; bUpper = true; }
	if (!Clip) { return nullptr; }
	const FString Name = Clip->GetName();
	for (const FDVKStrike& S : Weapon.Strikes) { if (Name == S.Clip) { return &S; } }
	return nullptr;
}

void FDVKHeavyFX::ToggleFire()
{
	bFireOn = !bFireOn;
	Elem->SetIdle(bFireOn && CVarLua.GetValueOnGameThread());
	if (!bFireOn && !bSweep) { Elem->Cancel(); }
	if (IsValid(FireRun)) { FireRun->FadeOut(0.15f, 0.f); }
	FireRun = nullptr;
	if (const float Vol = CVarTieng.GetValueOnGameThread(); bFireOn && CVarLua.GetValueOnGameThread() && Vol > 0.f)
	{
		// Tiếng đốt củi: bén ngay lúc bấm, cháy dọc lưỡi rồi tắt dần. Tệp dựng cho RunLength giây: cháy nhanh chậm khác đi thì đổi cao độ để tiếng vẫn tới gốc lưỡi cùng lúc với đường cháy.
		FireRun = Sound(TEXT("chay"), Vol, true, FMath::Clamp(Weapon.Element.RunLength / FMath::Max(0.1f, Elem->SpreadTime()), 0.5f, 2.f));
	}
	UE_LOG(LogDVK, Display, TEXT("Lua vu khi: %s, khung %llu"), bFireOn ? TEXT("bat") : TEXT("tat"), GFrameCounter);
}

void FDVKHeavyFX::LightEvents(float From, float To)
{
	const auto Hit = [From, To](float F) { return From * 30.f < F && To * 30.f >= F; };
	const FDVKStrike& S = *Light1;
	if (Hit(S.Peak - 1.3f)) { Sound(TEXT("xe"), (0.30f + 0.55f * S.Power) * (bElem ? 0.55f : 1.f), false, S.Pitch); }
	if (Hit(S.Peak)) { LightPeak(); }
	if (Hit(S.End)) { Hold = S.Hold; }
	if (S.bStomp && (bElem || bPlain) && Hit(S.End)) { Elem->Kick(); }
	if (S.bStomp && Hit(S.End - 1.f))
	{
		Sound(TEXT("dap"), 0.5f, false, 1.1f);
		Sound(TEXT("tan"), 0.4f, true);
		if (bElem || bPlain) { return; }
		FVector P = K->GetMesh()->GetSocketLocation(TEXT("ball_r")); P.Z = Floor + 6.f;
		for (int32 I = 0; I < 12; ++I)
		{
			const float A = FMath::FRandRange(0.f, 2.f * PI);
			Emit(EKind::Dust, P, FVector(FMath::Cos(A), FMath::Sin(A), 0.f) * FMath::FRandRange(50.f, 180.f) + FVector(0, 0, FMath::FRandRange(6.f, 30.f)), FMath::FRandRange(0.4f, 0.8f), FMath::FRandRange(8.f, 16.f));
		}
	}
}

void FDVKHeavyFX::LightPeak()
{
	// Vệt nhấn: tiếp tuyến của vòng chém tại đúng điểm chém, mảnh và loé nhanh.
	bArc = true;
	const FDVKBladePath& P = PathOf(*Light1);
	int32 At = 1;
	while (At + 2 < P.F.Num() && P.F[At] < Light1->Peak) { ++At; }
	LineDir = StrokeX.TransformVector(P.Tip[At + 1] - P.Tip[At - 1]).GetSafeNormal(UE_SMALL_NUMBER, K->GetActorRightVector());
	LineAt = StrokeX.TransformPosition(P.Tip[At]);
	ShakeLeft = 1.f;
	ShakePower = 0.42f * Light1->Power;
	if (!bElem && !bPlain) { LineAge = 0.f; Burst(FMath::RoundToInt(10.f * Light1->Power), FMath::RoundToInt(14.f * Light1->Power), 0.6f); }
	K->Kick = FMath::Max(K->Kick, 0.7f * Light1->Power);
	if (APlayerController* PC = Cast<APlayerController>(K->GetController())) { PC->PlayDynamicForceFeedback(0.5f * Light1->Power, 0.1f, true, true, true, true); }
	const FVector Fw = K->GetActorForwardVector(), Rt = K->GetActorRightVector();
	UE_LOG(LogDVK, Display, TEXT("LightFX %s: khung %llu, huong truoc %.2f phai %.2f len %.2f, mui cao %.0f, truoc nguoi %.0f, lech phai %.0f"), Light1->Clip, GFrameCounter, LineDir | Fw, LineDir | Rt, LineDir.Z, Tip.Z - Floor, (Tip - K->GetActorLocation()) | Fw, (Tip - K->GetActorLocation()) | Rt);
}

void FDVKHeavyFX::Burst(int32 Sparks, int32 Embers, float Reach)
{
	for (int32 I = 0; I < Sparks; ++I)
	{
		const float S = FMath::FRandRange(-0.45f, 0.8f);
		const FVector Dir = (LineDir * FMath::FRandRange(0.35f, 1.f) + FMath::VRand() * 0.55f + FVector(0, 0, 0.22f)).GetSafeNormal();
		FVector P = LineAt + LineDir * S * 120.f * Reach; P.Z = FMath::Max(P.Z, Floor + 4.0);
		Emit(EKind::Spark, P, Dir * FMath::FRandRange(260.f, 1150.f) * Reach, FMath::FRandRange(0.22f, 0.62f), FMath::FRandRange(0.7f, 1.5f));
	}
	for (int32 I = 0; I < Embers; ++I)
	{
		FVector P = LineAt + LineDir * FMath::FRandRange(-90.f, 90.f) * Reach + FMath::VRand() * 28.f; P.Z = FMath::Max(P.Z, Floor + 4.0);
		Emit(EKind::Ember, P, FMath::VRand() * 190.f * Reach + FVector(0, 0, 60.f), FMath::FRandRange(0.8f, 1.7f), FMath::FRandRange(0.8f, 1.7f));
	}
}

void FDVKHeavyFX::EndMove()
{
	Elem->Cancel();
	if (IsValid(Vu) && Light1 && Pos * 30.f < Light1->Peak) { Vu->FadeOut(0.06f, 0.f); } // bị ngắt trước nhát chém
	Vu = nullptr;
	Pos = -1.f; Hold = 0.f; Rate = 1.f; HeatGoal = 0.f; EmberDebt = 0.f;
	if (IsValid(Rumble)) { Rumble->FadeOut(0.05f, 0.f); }
	Rumble = nullptr;
}

void FDVKHeavyFX::Shake(float Dt)
{
	if (ShakeLeft <= 0.f) { return; }
	ShakeLeft = FMath::Max(0.f, ShakeLeft - Dt / 0.36f);
	const float A = ShakeLeft * ShakeLeft * ShakePower * CVarShake.GetValueOnGameThread(), W = Time * 2.f * PI;
	// Lắc nhiều tần số, tắt dần; hết thì về đúng 0.
	K->Camera->SetRelativeLocation(FVector(0.f, 2.6f * FMath::Sin(W * 17.f), 4.2f * FMath::Sin(W * 13.f + 1.f) - 3.f * ShakeLeft) * A);
	K->Camera->SetRelativeRotation(FRotator(0.75f * FMath::Sin(W * 15.f + 0.6f), 0.4f * FMath::Sin(W * 19.f), 0.9f * FMath::Sin(W * 11.f + 2.f)) * A);
}

const FDVKBladePath& FDVKHeavyFX::PathOf(const FDVKStrike& S)
{
	if (const FDVKBladePath* Had = Paths.Find(&S)) { return *Had; }
	const double Top = K->GetSword()->GetStaticMesh()->GetBoundingBox().Max.Z;
	const FDVKBladePath& P = Paths.Add(&S, FDVKBladePath::Read(LoadObject<UAnimSequence>(nullptr, *FString::Printf(TEXT("%s/%s.%s"), Weapon.AnimDir, S.Clip, S.Clip)), Weapon.Bone, Weapon.Root * Top, Weapon.Tip * Top, S.Trail, S.End));
	UE_LOG(LogDVK, Display, TEXT("NetChem %s: %d diem, dai %.0f cm, gay lon nhat %.1f do"), S.Clip, P.U.Num(), P.Len, P.Bend);
	return P;
}

void FDVKHeavyFX::Sweep(float Dt, float F, bool bUpper)
{
	const FDVKStrike& S = *Light1;
	if (F < S.Trail || (F > S.End && !bSweep)) { bSweep = false; return; }
	const FDVKBladePath& P = PathOf(S);
	if (P.U.Num() < 3) { return; }
	const FTransform& X = K->GetMesh()->GetComponentTransform();
	const float U = P.At(F);
	int32 At = 0;
	while (At + 1 < P.U.Num() && P.U[At] < U) { ++At; }
	const FVector PB = X.TransformPosition(P.Base[At]), PT = X.TransformPosition(P.Tip[At]);
	StrokeX = X;
	if (bUpper) // hông theo bước chân: xoay cả vòng cho trùng lưỡi kiếm thật
	{
		const FQuat Q = FQuat::FindBetweenVectors(PT - PB, Tip - Base);
		StrokeX = X * FTransform(Q, Base - Q.RotateVector(PB));
	}
	if (bElem)
	{
		TArray<FDVKElementFX::FPoint> Pts;
		for (int32 I = 0; I < P.U.Num(); I += I + 2 < P.U.Num() || I + 1 == P.U.Num() ? 2 : 1) { Pts.Add({ P.U[I], StrokeX.TransformPosition(P.Base[I]), StrokeX.TransformPosition(P.Tip[I]) }); }
		Elem->Sweep(Weapon.Element.Strikes[S.Id], !bSweep, F >= S.End ? 1.f : U, MoveTemp(Pts));
		bSweep = F < S.End; Stroke = nullptr;
		if (!bSweep) { UE_LOG(LogDVK, Display, TEXT("Lua %s xong: khung %llu, lech luoi that %.1f cm"), S.Clip, GFrameCounter, (float)(StrokeX.TransformPosition(P.Tip.Last()) - Tip).Size()); }
		return;
	}
	if (!bSweep)
	{
		bSweep = true; Stroke = &S; StrokeU = 0.f; StrokeAge = 0.f; StrokeSeed = FMath::FRand();
		// Vòng chém nằm ngang tầm mắt thì chỉ còn một sợi: nghiêng bề rộng về phía camera, mép ngoài giữ nguyên đường mũi kiếm.
		double Face = 0.0, Side = 0.0;
		for (int32 I = 1; I < P.U.Num(); ++I)
		{
			const FVector O = StrokeX.TransformPosition(P.Tip[I]), T = StrokeX.TransformVector(P.Tip[I] - P.Tip[I - 1]).GetSafeNormal(), L = StrokeX.TransformVector(P.Tip[I] - P.Base[I]).GetSafeNormal(), E = (Eye - O).GetSafeNormal();
			Face += FMath::Abs(FVector::CrossProduct(T, L).GetSafeNormal() | E); Side += FVector::CrossProduct(T, E).GetSafeNormal() | L;
		}
		Face /= P.U.Num() - 1;
		StrokeTilt = 0.6f * (1.f - FMath::Clamp((float)Face / 0.5f, 0.f, 1.f)); StrokeSide = Side < 0.0 ? -1.f : 1.f;
	}
	// Tia lửa sinh trên vòng, bay theo tiếp tuyến. Vệt trơn thì không có.
	for (float Debt = bPlain ? 0.f : 46.f * S.Power * (U - StrokeU) + FMath::FRand(); Debt >= 1.f; Debt -= 1.f)
	{
		const float V = FMath::FRandRange(StrokeU, U);
		int32 I = 1;
		while (I + 1 < P.U.Num() && P.U[I] < V) { ++I; }
		const FVector T = StrokeX.TransformVector(P.Tip[I] - P.Tip[I - 1]).GetSafeNormal();
		Emit(EKind::Spark, StrokeX.TransformPosition(FMath::Lerp(P.Base[I], P.Tip[I], FMath::FRandRange(0.7f, 1.05f))), (T + FMath::VRand() * 0.12f) * FMath::FRandRange(240.f, 760.f), FMath::FRandRange(0.18f, 0.45f), FMath::FRandRange(0.6f, 1.2f));
	}
	// Tàn lửa rơi lại dọc cung chém.
	for (float Debt = bPlain ? 0.f : 34.f * S.Power * (U - StrokeU) + FMath::FRand(); Debt >= 1.f; Debt -= 1.f)
	{
		const int32 I = FMath::Clamp(FMath::RoundToInt(FMath::FRandRange(StrokeU, U) * (P.U.Num() - 1)), 0, P.U.Num() - 1);
		Emit(EKind::Ember, StrokeX.TransformPosition(FMath::Lerp(P.Base[I], P.Tip[I], FMath::FRandRange(0.75f, 1.02f))), FMath::VRand() * 45.f + FVector(0, 0, 55.f), FMath::FRandRange(0.5f, 1.2f), FMath::FRandRange(0.8f, 1.7f));
	}
	StrokeU = U;
	if (F >= S.End)
	{
		bSweep = false;
		UE_LOG(LogDVK, Display, TEXT("NetChem %s xong: khung %llu, nghieng %.2f, lech luoi that %.1f cm"), S.Clip, GFrameCounter, StrokeTilt, (float)(StrokeX.TransformPosition(P.Tip.Last()) - Tip).Size());
	}
}

