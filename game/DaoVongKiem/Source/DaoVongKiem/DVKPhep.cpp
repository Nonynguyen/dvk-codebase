// Mode phép: đánh thường của gió và sét. Clip, ảnh, tiếng nhập bằng pipeline/ue_phep/p2_nhap.py vào /Game/DVK/Phep.
#include "DVKPhep.h"
#include "DVKAnimInstance.h"
#include "DVKKnight.h"
#include "DaoVongKiem.h"
#include "Animation/AnimSequence.h"
#include "Components/PointLightComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Components/TextRenderComponent.h"
#include "Engine/GameViewportClient.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Materials/MaterialInterface.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "ProceduralMeshComponent.h"
#include "Sound/SoundBase.h"
#include "Styling/CoreStyle.h"
#include "Widgets/SBoxPanel.h"
#include "Widgets/SOverlay.h"
#include "Widgets/Text/STextBlock.h"

namespace
{
	// Clip lặp: nhịp bắn (giây) và phát đầu tính từ đầu clip. Gió: 2 phát một vòng 0,667 s. Sét: 1 phát một vòng 0,65 s.
	constexpr float Beat[2] = { 1.f / 3.f, 0.65f }, First = 0.1f;
	constexpr float Damage[2] = { 8.f, 18.f }, Range[2] = { 6000.f, 3500.f };
	constexpr float DartSpeed = 3800.f, FadeIn = 0.09f, FadeOut = 0.2f, Linger[2] = { 0.22f, 0.45f };
	const FLinearColor Dust(0.62f, 0.53f, 0.40f), Pale(0.93f, 0.89f, 0.80f), Violet(0.55f, 0.32f, 1.f);

	template <class A> A* Get(const TCHAR* Name)
	{
		A* O = LoadObject<A>(nullptr, *FString::Printf(TEXT("/Game/DVK/Phep/%s.%s"), Name, Name), nullptr, LOAD_NoWarn | LOAD_Quiet);
		if (!O) { UE_LOG(LogDVK, Error, TEXT("PHEP thieu %s, chay pipeline/ue_phep/nhap.sh"), Name); }
		return O;
	}
	float Ss(float A, float B, float X) { return FMath::SmoothStep(A, B, X); }
}

// ---------------------------------------------------------------- bù nhìn
ADVKBuNhin::ADVKBuNhin()
{
	PrimaryActorTick.bCanEverTick = true;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Goc"));
	Mesh = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Than"));
	Mesh->SetupAttachment(RootComponent);
	Mesh->SetCollisionProfileName(TEXT("BlockAllDynamic"));
	Mesh->SetCollisionResponseToChannel(ECC_Camera, ECR_Ignore);
	Text = CreateDefaultSubobject<UTextRenderComponent>(TEXT("Mau"));
	Text->SetupAttachment(RootComponent);
	Text->SetRelativeLocation(FVector(0, 0, 235.f));
	Text->SetHorizontalAlignment(EHTA_Center);
	Text->SetWorldSize(24.f);
	Text->SetCollisionEnabled(ECollisionEnabled::NoCollision);
}

void ADVKBuNhin::Hit(float D, const FVector& Dir, float Force)
{
	if (Down > 0.f) { return; }
	Health = FMath::Max(0.f, Health - D);
	TiltVel += FVector2D(Dir.X, Dir.Y).GetSafeNormal() * Force;
	if (Health <= 0.f) { Down = 3.f; }
}

FTransform ADVKBuNhin::Body() const { return Mesh->GetComponentTransform(); }

void ADVKBuNhin::Tick(float Dt)
{
	Super::Tick(Dt);
	if (!Mesh->GetStaticMesh()) { Mesh->SetStaticMesh(Get<UStaticMesh>(TEXT("SM_BuNhin"))); }
	const float H = FMath::Min(Dt, 0.033f);
	Caught -= Dt;
	Wind = FMath::Max(0.f, Wind - Dt);
	Shock = FMath::Max(0.f, Shock - Dt);
	Charge = Down > 0.f && !bAir ? 0.f : FMath::Max(0.f, Charge - Dt);
	if (Charge > 0.f) { for (Sting += Dt; Sting > 0.5f; Sting -= 0.5f) { Hit(3.f, FVector::ZeroVector, 0.f); } }
	if (bAir)
	{
		const FVector Base = GetActorLocation(), Was = Off;
		Tumble += H * FMath::Min(AirT * 2.5f, 4.5f);
		if (Caught > 0.f) // bay vòng quanh lốc, lên dần tới ~4 m
		{
			AirT += H;
			const FVector D = Base + Off - CatchC;
			const float An = FMath::Atan2(D.Y, D.X) + FMath::Min(0.6f + AirT * 2.2f, 3.6f) * H, R = FMath::FInterpTo((float)D.Size2D(), CatchR, H, 2.2f);
			Off = CatchC + FVector(FMath::Cos(An) * R, FMath::Sin(An) * R, 0.f) - Base;
			Off.Z = FMath::FInterpTo(Was.Z, FMath::Min(150.f * AirT * AirT, 400.f + 45.f * FMath::Sin(AirT * 2.3f)), H, 6.f);
			OffVel = (Off - Was) / H;
		}
		else
		{
			OffVel.Z -= 980.f * H;
			Off += OffVel * H;
			if (Off.Z <= 0.f) { Off.Z = 0.f; bAir = false; Down = 3.f; Tilt = FVector2D(OffVel.X, OffVel.Y).GetSafeNormal() * 1.3f; }
		}
	}
	else if (Down > 0.f)
	{
		Down -= Dt;
		const FVector2D To = (Tilt.IsNearlyZero() ? FVector2D(1, 0) : Tilt.GetSafeNormal()) * (Down > 0.5f ? 1.45f : 0.f);
		Tilt = FMath::Vector2DInterpTo(Tilt, To, H, Down > 0.5f ? 7.f : 9.f);
		TiltVel = FVector2D::ZeroVector;
		if (Down < 0.5f) { Off = FMath::VInterpTo(Off, FVector::ZeroVector, H, 9.f); }
		if (Down <= 0.f) { Down = 0.f; Health = 100.f; Off = FVector::ZeroVector; }
	}
	else
	{
		TiltVel += (Tilt * -230.f - TiltVel * 9.f) * H; // lò xo: giật rồi lắc về trong khoảng nửa giây
		Tilt += TiltVel * H;
	}
	const float A = FMath::Min(Tilt.Size(), 1.5f);
	const FVector Ax = FVector::CrossProduct(FVector::UpVector, FVector(Tilt.X, Tilt.Y, 0.f)).GetSafeNormal();
	AirMix = FMath::FInterpConstantTo(AirMix, bAir ? 1.f : 0.f, H, bAir ? 3.f : 6.f);
	const FQuat Stand = GetActorQuat() * FQuat(FVector::UpVector, -HALF_PI), Rot = FQuat::Slerp(FQuat(Ax.IsNearlyZero() ? FVector::ForwardVector : Ax, A) * Stand, FQuat(FVector(0.35f, 0.8f, 0.5f).GetSafeNormal(), Tumble) * Stand, AirMix);
	const FVector Mid(0.f, 0.f, 110.f); // trên không thì lộn quanh giữa thân, dưới đất thì nghiêng quanh chân cọc
	Mesh->SetWorldLocationAndRotation(GetActorLocation() + Off + (Mid - Rot.RotateVector(Mid)) * AirMix, Rot);
	Text->SetWorldLocation(GetActorLocation() + Off + FVector(0.f, 0.f, 235.f));
	Text->SetText(FText::FromString(FString::Printf(TEXT("%.0f"), Health)));
	Text->SetTextRenderColor(Health > 50.f ? FColor(210, 235, 200) : Health > 20.f ? FColor(250, 200, 90) : FColor(255, 90, 70));
	if (const APlayerCameraManager* C = UGameplayStatics::GetPlayerCameraManager(this, 0)) { Text->SetWorldRotation((C->GetCameraLocation() - Text->GetComponentLocation()).Rotation()); }
}

// ---------------------------------------------------------------- phép
UDVKPhep::UDVKPhep()
{
	PrimaryComponentTick.bCanEverTick = true;
	PrimaryComponentTick.TickGroup = TG_PostPhysics; // sau khi xương của khung này đã tính, để đạn ra đúng lòng bàn tay
}

void UDVKPhep::BeginPlay()
{
	Super::BeginPlay();
	K = Cast<ADVKKnight>(GetOwner());
	if (!K) { return; }
	Rnd.Initialize(7);
	Clips = { Get<UAnimSequence>(TEXT("AS_P_Gio")), Get<UAnimSequence>(TEXT("AS_P_Set")) };
	for (int32 I = 1; I <= 4; ++I) { SGio.Add(Get<USoundBase>(*FString::Printf(TEXT("SFX_Gio_Ban_%02d"), I))); STrung.Add(Get<USoundBase>(*FString::Printf(TEXT("SFX_Gio_Trung_%02d"), I))); }
	for (int32 I = 1; I <= 3; ++I) { SSet.Add(Get<USoundBase>(*FString::Printf(TEXT("SFX_Set_Ban_%02d"), I))); }
	Mats = { Get<UMaterialInterface>(TEXT("M_PhepBui")), Get<UMaterialInterface>(TEXT("M_PhepSang")), Get<UMaterialInterface>(TEXT("MI_Bu_go")), Get<UMaterialInterface>(TEXT("M_PhepTia")) };
	BigClips = { Get<UAnimSequence>(TEXT("AS_P_Loc")), Get<UAnimSequence>(TEXT("AS_P_SetLon")) };
	SBig = { Get<USoundBase>(TEXT("SFX_Loc_01")), Get<USoundBase>(TEXT("SFX_SetLon_Tu_01")), Get<USoundBase>(TEXT("SFX_SetLon_Ban_01")), Get<USoundBase>(TEXT("SFX_SetLon_Ban_02")), Get<USoundBase>(TEXT("SFX_LocSet_01")) };
	Beam.Age = -1.f;
	if (UMaterialInterface* M = Get<UMaterialInterface>(TEXT("M_PhepLoc")))
	{
		LocMat = UMaterialInstanceDynamic::Create(M, this);
		LocMesh = NewObject<UStaticMeshComponent>(K, TEXT("PhepLoc"));
		LocMesh->SetUsingAbsoluteLocation(true); LocMesh->SetUsingAbsoluteRotation(true); LocMesh->SetUsingAbsoluteScale(true);
		LocMesh->SetupAttachment(K->GetRootComponent());
		LocMesh->SetStaticMesh(LoadObject<UStaticMesh>(nullptr, TEXT("/Engine/BasicShapes/Cube.Cube")));
		LocMesh->SetMaterial(0, LocMat);
		LocMesh->SetCollisionEnabled(ECollisionEnabled::NoCollision);
		LocMesh->SetCastShadow(false);
		LocMesh->SetVisibility(false);
		LocMesh->RegisterComponent();
		LocMesh->SetWorldTransform(FTransform(FQuat::Identity, FVector::ZeroVector, FVector(13.f, 13.f, 13.6f)));
	}
	Mesh = NewObject<UProceduralMeshComponent>(K, TEXT("PhepMesh"));
	Mesh->SetUsingAbsoluteLocation(true); Mesh->SetUsingAbsoluteRotation(true); Mesh->SetUsingAbsoluteScale(true);
	Mesh->SetupAttachment(K->GetRootComponent());
	Mesh->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	Mesh->SetCastShadow(false);
	Mesh->RegisterComponent();
	Mesh->SetWorldTransform(FTransform::Identity);
	for (int32 I = 0; I < 6; ++I) // tay, chỗ trúng, trong lốc sét, ba bù nhìn tích điện
	{
		UPointLightComponent* L = NewObject<UPointLightComponent>(K);
		L->SetUsingAbsoluteLocation(true);
		L->SetupAttachment(K->GetRootComponent());
		L->SetIntensityUnits(ELightUnits::Candelas);
		L->SetLightColor(FLinearColor(0.62f, 0.42f, 1.f));
		L->SetAttenuationRadius(I == 1 ? 900.f : I > 2 ? 420.f : 600.f);
		L->SetCastShadows(false);
		L->SetIntensity(0.f);
		L->RegisterComponent();
		Lights.Add(L);
	}
	const FVector F = K->GetActorForwardVector(), R = K->GetActorRightVector();
	const FVector2D At[] = { { 900.f, 0.f }, { 1300.f, 320.f }, { 1700.f, -350.f } };
	for (const FVector2D& P : At)
	{
		const FVector G = K->GetActorLocation() + F * P.X + R * P.Y;
		FHitResult H;
		FCollisionQueryParams Q(NAME_None, false, K);
		if (!GetWorld()->LineTraceSingleByChannel(H, G + FVector(0, 0, 600.f), G - FVector(0, 0, 1500.f), ECC_Visibility, Q)) { continue; }
		if (ADVKBuNhin* B = GetWorld()->SpawnActor<ADVKBuNhin>(H.ImpactPoint, (-F).Rotation())) { Dummies.Add(B); }
	}
	if (UGameViewportClient* VC = GetWorld()->GetGameViewport())
	{
		const TSharedRef<SHorizontalBox> Bar = SNew(SHorizontalBox);
		for (int32 I = 0; I < 2; ++I)
		{
			TWeakObjectPtr<UDVKPhep> W = this;
			Bar->AddSlot().AutoWidth().Padding(16.f, 0.f)
			[ SNew(STextBlock).Font(FCoreStyle::GetDefaultFontStyle("Bold", 15)).ShadowOffset(FVector2D(1.f, 1.f))
				.Text_Lambda([W, I] { const float C = W.IsValid() ? W->Cd[I] : 0.f; const TCHAR* N = I ? TEXT("E  Sét lớn") : TEXT("Q  Lốc xoáy"); return FText::FromString(C > 0.f ? FString::Printf(TEXT("%s  %.1f"), N, C) : FString(N)); })
				.ColorAndOpacity_Lambda([W, I] { return FSlateColor(W.IsValid() && W->Cd[I] > 0.f ? FLinearColor(0.5f, 0.5f, 0.5f, 0.7f) : I ? FLinearColor(0.75f, 0.6f, 1.f) : FLinearColor(0.95f, 0.85f, 0.65f)); }) ];
		}
		SAssignNew(Cross, SOverlay).Visibility(EVisibility::HitTestInvisible)
			+ SOverlay::Slot().HAlign(HAlign_Center).VAlign(VAlign_Center)
			[ SNew(STextBlock).Text(FText::FromString(TEXT("•"))).Font(FCoreStyle::GetDefaultFontStyle("Bold", 16)).ColorAndOpacity(FLinearColor(1.f, 1.f, 1.f, 0.8f)).ShadowOffset(FVector2D(1.f, 1.f)) ]
			+ SOverlay::Slot().HAlign(HAlign_Center).VAlign(VAlign_Bottom).Padding(0.f, 0.f, 0.f, 36.f) [ Bar ];
		VC->AddViewportWidgetContent(Cross.ToSharedRef(), 5);
	}
	const bool bOnlySet = FParse::Param(FCommandLine::Get(), TEXT("DVKPhepThuSet")); // chỉ quay sét lớn, bỏ đoạn lốc
	bTestBig = bOnlySet || FParse::Param(FCommandLine::Get(), TEXT("DVKPhepThuLon"));
	if (bOnlySet) { TestStep = 1; TestSkip = 6.f; }
	bTestCombo = FParse::Param(FCommandLine::Get(), TEXT("DVKPhepThuCombo"));
	if (FParse::Param(FCommandLine::Get(), TEXT("DVKPhepThuNoi"))) { bTestCombo = true; TestStep = 1; TestSkip = 13.f; } // chỉ quay Q nối E
	bTest = bTestCombo || bTestBig || FParse::Param(FCommandLine::Get(), TEXT("DVKPhepThu"));
	UE_LOG(LogDVK, Display, TEXT("PHEP san sang, bu nhin %d"), Dummies.Num());
}

void UDVKPhep::EndPlay(const EEndPlayReason::Type Reason)
{
	if (UGameViewportClient* VC = GetWorld() ? GetWorld()->GetGameViewport() : nullptr) { if (Cross) { VC->RemoveViewportWidgetContent(Cross.ToSharedRef()); } }
	Cross.Reset();
	if (Reason == EEndPlayReason::Destroyed) { for (ADVKBuNhin* B : Dummies) { if (IsValid(B)) { B->Destroy(); } } } // đổi về kiếm
	Dummies.Reset();
	Super::EndPlay(Reason);
}

void UDVKPhep::Hold(int32 E, bool bOn) { bWant[E] = bOn; if (bOn) { Pending = E; } }

bool UDVKPhep::AimAt(FVector& Out) const
{
	FVector Eye; FRotator Rot;
	const APlayerController* PC = Cast<APlayerController>(K->GetController());
	if (!PC) { return false; }
	PC->GetPlayerViewPoint(Eye, Rot);
	const FVector D = Rot.Vector();
	// Bắt đầu dò từ ngang người chơi, để không trúng vật nằm giữa camera và lưng.
	const FVector A = Eye + D * FMath::Max(0.f, FVector::DotProduct(K->GetActorLocation() - Eye, D) + 60.f);
	FHitResult H;
	FCollisionQueryParams Q(NAME_None, false, K);
	Out = GetWorld()->LineTraceSingleByChannel(H, A, A + D * 8000.f, ECC_Visibility, Q) ? H.ImpactPoint : A + D * 8000.f;
	return true;
}

FVector UDVKPhep::HandAt(FName Bone) const
{
	const FVector W = K->GetMesh()->GetSocketLocation(Bone), M = K->GetMesh()->GetSocketLocation(Bone == TEXT("hand_r") ? TEXT("middle_02_r") : TEXT("middle_02_l"));
	return M + (M - W).GetSafeNormal() * 9.f;
}

void UDVKPhep::Body(float Dt)
{
	UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(K->GetMesh()->GetAnimInstance());
	UCharacterMovementComponent* Move = K->GetCharacterMovement();
	if (!AI || BodyBig(Dt)) { return; }
	const bool bBusy = K->IsSlashing(); // lướt, nhảy: nhường toàn thân
	int32 Need = -1;
	if (!bBusy) { Need = Pending >= 0 ? Pending : bWant[Gio] ? Gio : bWant[Set] ? Set : -1; }
	if (Cur >= 0 && Need >= 0 && Need != Cur && Clips[Need])
	{
		Weight -= Dt / 0.07f; // đổi hệ: rút nhanh rồi vào dáng mới
		if (Weight <= 0.f) { Cur = -1; }
	}
	if (Cur < 0 && Need >= 0 && Clips[Need]) { Cur = Need; T = 0.f; Weight = 0.f; Since = 0.f; }
	if (Cur >= 0)
	{
		const float Before = T;
		T += Dt;
		Since += Dt;
		const bool bGo = Need == Cur;
		// Phát kế tiếp nằm ở First + n * Beat.
		const int32 N0 = FMath::FloorToInt((Before - First) / Beat[Cur] + 1.f), N1 = FMath::FloorToInt((T - First) / Beat[Cur] + 1.f);
		if (N1 > N0 && N1 > 0 && bGo) { Fire(Cur); Since = 0.f; Pending = -1; }
		const bool bHold = bGo || (Since < Linger[Cur] && Need < 0);
		if (Need < 0 || bGo) { Weight = FMath::Clamp(Weight + (bHold && !bBusy ? Dt / FadeIn : -Dt / (bBusy ? 0.08f : FadeOut)), 0.f, 1.f); }
		if (Weight <= 0.f) { Cur = -1; }
	}
	AI->bUpperDriven = true;
	AI->Upper = Cur >= 0 ? Clips[Cur].Get() : nullptr;
	AI->UpperTime = Cur >= 0 ? FMath::Fmod(T, Clips[Cur]->GetPlayLength()) : 0.f;
	AI->UpperWeight = Cur >= 0 ? Ss(0.f, 1.f, Weight) : 0.f;

	// Hướng người: thân trên luôn theo tâm ngắm, hông xoay theo hướng chạy, chạy lùi thì phát ngược vòng bước.
	const FRotator Aim = K->GetControlRotation();
	const FVector Vel = K->GetVelocity();
	const float Sp = Vel.Size2D();
	const bool bAim = Cur >= 0 && Need >= 0 ? true : Cur >= 0 && Weight > 0.3f;
	Move->bOrientRotationToMovement = !bAim;
	bool bBack = false;
	if (bAim && !bBusy)
	{
		float Rel = Sp > 30.f ? FMath::FindDeltaAngleDegrees((float)Aim.Yaw, (float)Vel.Rotation().Yaw) : 0.f;
		bBack = FMath::Abs(Rel) > 100.f;
		if (bBack) { Rel = FRotator::NormalizeAxis(Rel - 180.f); }
		const float Goal = Aim.Yaw + FMath::Clamp(Rel, -60.f, 60.f);
		K->SetActorRotation(FMath::RInterpTo(K->GetActorRotation(), FRotator(0.f, Goal, 0.f), Dt, 16.f));
	}
	const float Twist = bAim ? FMath::Clamp(FMath::FindDeltaAngleDegrees((float)K->GetActorRotation().Yaw, (float)Aim.Yaw), -90.f, 90.f) : 0.f;
	AI->UpperYaw = bAim ? Twist : FMath::FInterpTo(AI->UpperYaw, 0.f, Dt, 10.f);
	AI->UpperPitch = FMath::FInterpTo(AI->UpperPitch, bAim ? FMath::Clamp(FRotator::NormalizeAxis(Aim.Pitch) + 4.f, -35.f, 35.f) : 0.f, Dt, 18.f);
	AI->bReverse = bBack;
	AI->UpperFull = FMath::FInterpConstantTo(AI->UpperFull, Sp < 15.f ? 1.f : 0.f, Dt, 6.f); // đứng yên: dùng cả dáng chân của clip
}

void UDVKPhep::Fire(int32 E)
{
	FVector Aim;
	if (!AimAt(Aim)) { return; }
	const FVector Fwd = FRotator(0.f, K->GetControlRotation().Yaw, 0.f).Vector();
	// Gió: tay nào đang ở trước là tay vừa đẩy ra. Sét: tay phải.
	const FName Hand = E == Set || FVector::DotProduct(HandAt(TEXT("hand_r")) - HandAt(TEXT("hand_l")), Fwd) > 0.f ? TEXT("hand_r") : TEXT("hand_l");
	const FVector P = HandAt(Hand), D = (Aim - P).GetSafeNormal();
	++Shots[E];
	if (E == Gio)
	{
		FDart& A = Darts.AddDefaulted_GetRef();
		A.P = A.Start = P; A.Dir = D; A.Seed = Rnd.RandHelper(100000);
		FVector X, Y; D.FindBestAxisVectors(X, Y);
		for (int32 I = 0; I < 14; ++I) // vòng khí ép ra từ lòng bàn tay
		{
			const float An = I * 2.f * PI / 14.f + Rnd.FRand() * 0.3f;
			const FVector O = X * FMath::Cos(An) + Y * FMath::Sin(An);
			Puff(P + O * 5.f, O * Rnd.FRandRange(150.f, 230.f) + D * 140.f, 5.f, Rnd.FRandRange(11.f, 17.f), Rnd.FRandRange(0.16f, 0.28f), 0.34f, FMath::Lerp(Dust, Pale, 0.5f), 7.f);
		}
		Play(SGio, P, 0.75f);
		return;
	}
	FHitResult H;
	FCollisionQueryParams Q(NAME_None, false, K);
	const bool bHit = GetWorld()->SweepSingleByChannel(H, P, P + D * Range[Set], FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(8.f), Q);
	FBolt& B = Bolts.AddDefaulted_GetRef();
	B.Hand = Hand; B.Seed = Rnd.RandHelper(100000); B.End = bHit ? H.ImpactPoint : P + D * Range[Set]; B.Normal = bHit ? H.ImpactNormal : -D; B.On = Cast<ADVKBuNhin>(H.GetActor()); B.bHit = bHit;
	Play(SSet, P, 0.9f);
	if (bHit) { Impact(Set, H, D); }
}

void UDVKPhep::Impact(int32 E, const FHitResult& H, const FVector& Dir)
{
	const FVector P = H.ImpactPoint, N = H.ImpactNormal;
	if (ADVKBuNhin* B = Cast<ADVKBuNhin>(H.GetActor()))
	{
		++Hits[E];
		if (E == Set) { B->Shock = 4.f; }
		if (E == Gio) { B->Wind = 4.f; }
		else if (B->Wind > 0.f && (!B->IsDown() || B->IsCaught())) { if (B->Charge <= 0.f) { ++Combo[0]; } B->Charge = 5.f; } // sét vào mục tiêu dính gió: tích điện
		B->Hit(Damage[E], Dir, E == Gio ? 3.2f : 5.5f);
	}
	const FLinearColor Col = E == Gio ? Dust : FLinearColor(0.62f, 0.52f, 0.85f);
	for (int32 I = 0; I < (E == Gio ? 26 : 16); ++I)
	{
		const FVector V = (N * 0.7f + Rnd.VRand()).GetSafeNormal() * Rnd.FRandRange(120.f, E == Gio ? 560.f : 380.f);
		Puff(P + N * 6.f, V, Rnd.FRandRange(6.f, 12.f), Rnd.FRandRange(22.f, 46.f), Rnd.FRandRange(0.35f, 0.8f), Rnd.FRandRange(0.3f, 0.55f), FMath::Lerp(Col, Pale, Rnd.FRand() * 0.35f), 5.f);
	}
	if (E == Set) { for (int32 I = 0; I < 34; ++I) { FSpark& S = Sparks.AddDefaulted_GetRef(); S.P = P; S.V = (N + Rnd.VRand() * 1.1f).GetSafeNormal() * Rnd.FRandRange(150.f, 700.f); S.Life = Rnd.FRandRange(0.12f, 0.5f); S.W = Rnd.FRandRange(0.25f, 0.6f); } }
	else { Play(STrung, P, 0.8f); }
}

void UDVKPhep::Puff(const FVector& P, const FVector& V, float R0, float R1, float Life, float Alpha, const FLinearColor& Col, float Drag, const FVector& Axis, float Stretch)
{
	if (Puffs.Num() > 900) { return; }
	FPuff& A = Puffs.AddDefaulted_GetRef();
	A.P = P; A.V = V; A.R0 = R0; A.R1 = R1; A.Life = Life; A.Alpha = Alpha; A.Col = Col; A.Drag = Drag; A.Axis = Axis; A.Stretch = Stretch;
	A.Rot = Rnd.FRandRange(0.f, 6.28f); A.Spin = Rnd.FRandRange(-1.6f, 1.6f); A.Tile = Rnd.RandHelper(16);
}

void UDVKPhep::TickDarts(float Dt)
{
	for (int32 I = Darts.Num() - 1; I >= 0; --I)
	{
		FDart& A = Darts[I];
		const FVector To = A.P + A.Dir * DartSpeed * Dt;
		FHitResult H;
		FCollisionQueryParams Q(NAME_None, false, K);
		const bool bHit = GetWorld()->SweepSingleByChannel(H, A.P, To, FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(10.f), Q);
		const float Step = bHit ? H.Distance : (To - A.P).Size();
		FVector X, Y; A.Dir.FindBestAxisVectors(X, Y);
		for (A.Trail += Step; A.Trail > 16.f; A.Trail -= 16.f) // vệt bụi xoắn, tan dần
		{
			const float S = A.Dist + Step - A.Trail, An = S * 0.045f + A.Seed;
			const FVector O = X * FMath::Cos(An) + Y * FMath::Sin(An);
			Puff(A.Start + A.Dir * S + O * 4.f, O * 26.f + A.Dir * 260.f, 5.f, Rnd.FRandRange(11.f, 19.f), Rnd.FRandRange(0.28f, 0.6f), 0.20f, FMath::Lerp(Dust, Pale, Rnd.FRand() * 0.4f), 5.f, A.Dir, 1.7f);
		}
		A.Dist += Step;
		A.P += A.Dir * Step;
		if (bHit) { Impact(Gio, H, A.Dir); }
		if (bHit || A.Dist > Range[Gio]) { Darts.RemoveAtSwap(I); }
	}
}

// ---------------------------------------------------------------- vẽ
void UDVKPhep::Quad(FBuf& B, const FVector& P, const FVector& X, const FVector& Y, const FVector& N, const FLinearColor& C, const FVector2D& A, const FVector2D& D)
{
	const int32 I = B.V.Num();
	B.V.Append({ P - X + Y, P + X + Y, P + X - Y, P - X - Y });
	B.UV.Append({ A, FVector2D(D.X, A.Y), D, FVector2D(A.X, D.Y) });
	for (int32 J = 0; J < 4; ++J) { B.N.Add(N); B.C.Add(C); }
	B.T.Append({ I, I + 1, I + 2, I, I + 2, I + 3 });
}

void UDVKPhep::Line(FBuf& B, const TArray<FVector>& Pts, const FVector& Eye, float W0, float W1, const FLinearColor& C)
{
	const int32 N = Pts.Num(), I0 = B.V.Num();
	if (N < 2) { return; }
	for (int32 I = 0; I < N; ++I)
	{
		const FVector Dir = (Pts[FMath::Min(I + 1, N - 1)] - Pts[FMath::Max(I - 1, 0)]).GetSafeNormal(), To = (Eye - Pts[I]).GetSafeNormal();
		// Bề rộng tối thiểu theo khoảng cách để tia mảnh ở xa không vỡ thành chấm.
		const float W = FMath::Max(FMath::Lerp(W0, W1, I / (float)(N - 1)), (float)FVector::Dist(Eye, Pts[I]) * 0.0007f) * 5.f;
		const FVector S = FVector::CrossProduct(Dir, To).GetSafeNormal() * W;
		B.V.Append({ Pts[I] - S, Pts[I] + S });
		B.UV.Append({ FVector2D(I, 0.f), FVector2D(I, 1.f) });
		B.N.Append({ To, To });
		B.C.Append({ C, C });
		if (I) { const int32 J = I0 + I * 2; B.T.Append({ J - 2, J - 1, J + 1, J - 2, J + 1, J }); }
	}
}

TArray<FVector> UDVKPhep::Jag(const TArray<FVector>& In, FRandomStream& R, float Kk, int32 Steps)
{
	TArray<FVector> P = In;
	for (int32 S = 0; S < Steps; ++S)
	{
		TArray<FVector> Q; Q.Reserve(P.Num() * 2);
		for (int32 I = 0; I + 1 < P.Num(); ++I)
		{
			const FVector D = P[I + 1] - P[I];
			Q.Add(P[I]);
			Q.Add(P[I] + D * R.FRandRange(0.38f, 0.62f) + FVector::CrossProduct(D, R.VRand()) * Kk * 1.6f);
		}
		Q.Add(P.Last());
		P = MoveTemp(Q);
	}
	return P;
}

void UDVKPhep::DrawBolts(FBuf& B, const FVector& Eye, float Dt)
{
	float L0 = 0.f, L1 = 0.f;
	const FLinearColor Hot(0.80f, 0.66f, 1.f), Cold(0.52f, 0.30f, 1.f);
	if (Cur == Set)
	{
		// Tụ nhanh trước mỗi phát: vài sợi nhảy quanh bàn tay, không chạm người.
		const float To = Beat[Set] - FMath::Fmod(T - First + Beat[Set], Beat[Set]);
		if (To < 0.2f && Pending != Gio && (bWant[Set] || Pending == Set))
		{
			const float E = 1.f - To / 0.2f;
			const FVector M = K->GetMesh()->GetSocketLocation(TEXT("middle_01_r"));
			FRandomStream R((int32)(Clock * 30.f) * 7);
			for (int32 I = 0; I < 3 + (int32)(5 * E); ++I)
			{
				const FVector A = R.VRand(), C = (A + R.VRand() * 0.6f).GetSafeNormal();
				const float Rr = R.FRandRange(10.f, 15.f);
				Line(B, Jag({ M + A * Rr, M + (A + C).GetSafeNormal() * Rr * 1.35f, M + C * Rr }, R, 0.2f, 3), Eye, 0.2f + 0.2f * E, 0.1f, Hot * (0.5f + E));
			}
			Lights[0]->SetWorldLocation(M); L0 = 9.f * E;
		}
	}
	for (int32 I = Bolts.Num() - 1; I >= 0; --I)
	{
		FBolt& A = Bolts[I];
		const float F = A.Age * 30.f; // khung 30/giây như bản mẫu
		if (F < 7.5f)
		{
			const int32 S = F < 2.f ? 0 : F < 4.f ? 1 : 2;
			const float Kk = (S == 0 ? 1.f : S == 1 ? 0.62f : 0.3f) * (1.f - 0.35f * (S == 0 ? F : S == 1 ? F - 2.f : F - 4.f) / 3.5f);
			FRandomStream R(A.Seed + S * 13);
			const FVector P = HandAt(A.Hand), D = A.End - P;
			const float Len = D.Size();
			FVector X, Y; D.GetSafeNormal().FindBestAxisVectors(X, Y);
			auto Off = [&](float U, float W) { return P + D * U + (X * R.FRandRange(-1.f, 1.f) + Y * R.FRandRange(-1.f, 1.f)) * W; };
			const float Wd = FMath::Min(7.f, Len * 0.012f);
			const TArray<FVector> Main = Jag({ P, Off(0.35f, Wd), Off(0.7f, Wd), A.End }, R, 0.03f, 6);
			Line(B, Main, Eye, 1.35f * Kk + 0.2f, 1.0f * Kk + 0.2f, Hot * (1.2f * Kk + 0.5f));
			if (S < 2)
			{
				Line(B, Jag({ P, Off(0.5f, Wd * 1.8f), A.End }, R, 0.045f, 6), Eye, 0.5f * Kk + 0.1f, 0.4f * Kk + 0.1f, Cold);
				for (int32 J = 0; J < (int32)(9 * Kk); ++J)
				{
					const FVector Q = Main[R.RandRange(4, Main.Num() - 5)];
					Line(B, Jag({ Q, Q + (D.GetSafeNormal() * 0.8f + R.VRand()) * R.FRandRange(15.f, 55.f) }, R, 0.17f, 4), Eye, 0.45f * Kk, 0.05f, Cold);
				}
			}
			FRandomStream R2(A.Seed + (int32)F * 31);
			for (int32 J = 0; A.bHit && J < (int32)(9 * Kk); ++J) { Line(B, Jag({ A.End, A.End + (A.Normal * 0.8f + R2.VRand()).GetSafeNormal() * R2.FRandRange(25.f, 80.f) }, R2, 0.2f, 4), Eye, 0.6f * Kk, 0.08f, Hot); }
			Lights[0]->SetWorldLocation(P); L0 = FMath::Max(L0, 22.f * Kk);
			if (A.bHit) { Lights[1]->SetWorldLocation(A.End + A.Normal * 45.f); L1 = FMath::Max(L1, 55.f * Kk); }
		}
		if (const ADVKBuNhin* On = A.On.Get(); On && F > 0.5f)
		{
			// Điện bò trên bù nhìn rồi tắt.
			FRandomStream R(A.Seed + (int32)(F / 1.5f) * 53);
			const float E = FMath::Exp(-F / 5.f);
			const FTransform Tr = On->GetRootComponent()->GetChildComponent(0)->GetComponentTransform();
			for (int32 J = 0; J < (int32)(8.f * E + 0.4f); ++J)
			{
				const float An = R.FRandRange(0.f, 6.28f), Z0 = R.FRandRange(60.f, 160.f);
				TArray<FVector> Pt;
				for (int32 U = 0; U < 3; ++U) { Pt.Add(Tr.TransformPosition(FVector(FMath::Cos(An + U * 0.7f) * 30.f, FMath::Sin(An + U * 0.7f) * 25.f, Z0 + U * R.FRandRange(-10.f, 14.f)))); }
				Line(B, Jag(Pt, R, 0.2f, 3), Eye, 0.35f, 0.15f, Hot * (0.4f + E));
			}
		}
		A.Age += Dt;
		if (F > 14.f) { Bolts.RemoveAtSwap(I); }
	}
	Lights[0]->SetIntensity(L0);
	Lights[1]->SetIntensity(L1);
	for (int32 I = Sparks.Num() - 1; I >= 0; --I)
	{
		FSpark& S = Sparks[I];
		S.Age += Dt;
		if (S.Age > S.Life) { Sparks.RemoveAtSwap(I); continue; }
		S.V += (FVector(0, 0, -780.f) - S.V * 2.4f) * Dt;
		S.P += S.V * Dt;
		Line(B, { S.P - S.V * 0.022f, S.P }, Eye, S.W * 0.4f, S.W, Hot * (1.3f * (1.f - S.Age / S.Life)));
	}
}

void UDVKPhep::Draw(float Dt)
{
	FVector Eye; FRotator Rot;
	const APlayerController* PC = Cast<APlayerController>(K->GetController());
	if (!PC || !Mesh) { return; }
	PC->GetPlayerViewPoint(Eye, Rot);
	FBuf B[4];
	TickLoc(B[2], Dt);
	TickChunks(B[2], Dt);
	struct FItem { FVector P, X, Y; float Dist; FLinearColor C; int32 Tile; };
	TArray<FItem> Items; Items.Reserve(Puffs.Num() + 64);
	auto Add = [&](const FVector& P, float R, float Rt, const FVector& Axis, float St, const FLinearColor& C, int32 Tile)
	{
		const FVector N = (Eye - P).GetSafeNormal();
		FVector X = FVector::CrossProduct(FVector::UpVector, N).GetSafeNormal(), Y = FVector::CrossProduct(N, X);
		const FVector Fl = Axis - N * FVector::DotProduct(Axis, N);
		const float Vis = Fl.Size(); // nhìn dọc trục thì không kéo dài
		if (Vis > 0.15f) { X = Fl / Vis; Y = FVector::CrossProduct(N, X); Items.Add({ P, X * R * FMath::Lerp(1.f, St, Vis), Y * R, (float)FVector::Dist(Eye, P), C, Tile }); return; }
		const float Co = FMath::Cos(Rt), Si = FMath::Sin(Rt);
		Items.Add({ P, (X * Co + Y * Si) * R, (Y * Co - X * Si) * R, (float)FVector::Dist(Eye, P), C, Tile });
	};
	for (int32 I = Puffs.Num() - 1; I >= 0; --I)
	{
		FPuff& A = Puffs[I];
		A.Age += Dt;
		if (A.Age >= A.Life) { Puffs.RemoveAtSwap(I); continue; }
		A.V *= FMath::Exp(-A.Drag * Dt);
		A.V.Z += 14.f * Dt;
		A.P += A.V * Dt;
		A.Rot += A.Spin * Dt;
		const float U = A.Age / A.Life;
		FLinearColor C = A.Col; C.A = A.Alpha * Ss(0.f, 0.08f, U) * FMath::Square(1.f - U);
		Add(A.P, FMath::Lerp(A.R0, A.R1, 1.f - FMath::Square(1.f - U)), A.Rot, A.Axis, A.Stretch, C, A.Tile);
	}
	for (const FDart& A : Darts)
	{
		// Viên gió: lõi đặc, ba dải bụi xoắn như mũi khoan, đầu nhọn, đuôi tơi. Dài ~85 cm, to nhất ~8 cm.
		FVector X, Y; A.Dir.FindBestAxisVectors(X, Y);
		FRandomStream R(A.Seed);
		const float Grow = Ss(0.f, 90.f, A.Dist), Turn = Clock * 38.f + A.Seed;
		for (int32 J = 0; J < 8; ++J)
		{
			const float S = J / 7.f, Rd = 5.8f * FMath::Pow(FMath::Min(1.f, S / 0.35f), 0.8f) * (1.f - 0.6f * Ss(0.35f, 1.f, S)) + 1.1f;
			FLinearColor C = FMath::Lerp(Pale, Dust, 0.55f + S * 0.45f) * 0.8f; C.A = 0.6f * (1.f - 0.75f * S);
			Add(A.P - A.Dir * S * 82.f * Grow, Rd * 1.35f, R.FRand() * 6.f, A.Dir, 2.1f, C, R.RandHelper(16));
		}
		for (int32 J = 0; J < 48; ++J)
		{
			const float S = (J + R.FRand()) / 48.f, An = (J % 3) * 2.094f - S * 8.f + Turn, Rd = 8.f * FMath::Pow(FMath::Min(1.f, S / 0.4f), 0.8f) * (1.f - 0.2f * S) * R.FRandRange(0.75f, 1.15f);
			FLinearColor C = J % 3 == 2 ? Dust * 0.55f : FMath::Lerp(Pale, Dust, R.FRand() * 0.5f); C.A = 0.85f * (1.f - 0.7f * S); // dải thứ ba tối để thấy rõ thớ xoắn
			Add(A.P - A.Dir * S * 88.f * Grow + (X * FMath::Cos(An) + Y * FMath::Sin(An)) * Rd, R.FRandRange(1.8f, 3.4f), 0.f, (A.Dir + (Y * FMath::Cos(An) - X * FMath::Sin(An)) * 0.7f).GetSafeNormal(), 3.2f, C, R.RandHelper(16));
		}
	}
	Items.Sort([](const FItem& L, const FItem& R) { return L.Dist > R.Dist; }); // xa vẽ trước
	for (const FItem& I : Items)
	{
		const FVector2D U0((I.Tile % 4) * 0.25f, (I.Tile / 4) * 0.25f);
		Quad(B[0], I.P, I.X * 1.55f, I.Y * 1.55f, (Eye - I.P).GetSafeNormal(), I.C, U0, U0 + FVector2D(0.25f, 0.25f)); // khối bụi chiếm khoảng 2/3 ô ảnh
	}
	DrawBolts(B[1], Eye, Dt);
	DrawBig(B[1], B[3], Eye, Dt);
	DrawLocSet(B[1], B[3], Eye, Dt);
	for (int32 S = 0; S < 4; ++S)
	{
		if (B[S].V.IsEmpty()) { Mesh->ClearMeshSection(S); continue; }
		Mesh->CreateMeshSection_LinearColor(S, B[S].V, B[S].T, B[S].N, B[S].UV, B[S].C, TArray<FProcMeshTangent>(), false, false);
		Mesh->SetMaterial(S, Mats[S]);
	}
}

void UDVKPhep::Play(const TArray<TObjectPtr<USoundBase>>& S, const FVector& At, float Vol) const
{
	if (USoundBase* A = S.Num() ? S[FMath::RandHelper(S.Num())].Get() : nullptr) { UGameplayStatics::PlaySoundAtLocation(this, A, At, Vol, FMath::FRandRange(0.95f, 1.05f)); }
}

void UDVKPhep::TickComponent(float Dt, ELevelTick Type, FActorComponentTickFunction* Fn)
{
	Super::TickComponent(Dt, Type, Fn);
	if (!K || !K->GetController() || Clips.Num() < 2) { return; }
	Clock += Dt;
	if (bTest) { if (bTestCombo) { SelfTestCombo(); } else if (bTestBig) { SelfTestBig(); } else { SelfTest(); } }
	Body(Dt);
	TickDarts(Dt);
	Draw(Dt);
}

/** -DVKPhepThuCombo: gió rồi sét (tích điện); gió rồi E (lốc sét tại chỗ); Q rồi E vào lốc (lốc nhiễm điện). */
void UDVKPhep::SelfTestCombo()
{
	APlayerController* PC = Cast<APlayerController>(K->GetController());
	const float S = Clock - 3.f + (Clock > 2.f ? TestSkip : 0.f);
	if (Dummies.Num() < 3) { return; }
	const int32 Ai = S < -0.3f ? 2 : S < 3.6f ? 0 : S < 13.f ? 1 : 0;
	const float Cao = (S > 6.3f && S < 12.f) || S > 16.8f ? 330.f : 105.f;
	const FRotator To = (Dummies[Ai]->GetActorLocation() + FVector(0, 0, Cao) - PC->PlayerCameraManager->GetCameraLocation()).Rotation();
	PC->SetControlRotation(FMath::RInterpTo(PC->GetControlRotation(), To, GetWorld()->GetDeltaSeconds(), S < 0.f ? 50.f : 9.f));
	const double Now = FPlatformTime::Seconds();
	if (TestLast > 0. && LocE > 0.5f) { TestMs[0] += (Now - TestLast) * 1000.; ++TestN[0]; TestMax[0] = FMath::Max(TestMax[0], (Now - TestLast) * 1000.); }
	TestLast = Now;
	const bool G = (S > 0.2f && S < 0.9f) || (S > 3.9f && S < 4.6f), L = (S > -1.1f && S < -0.9f) || (S > 1.4f && S < 1.6f); // phát đầu: sét không, vào bù nhìn chưa dính gió
	if (G != bWant[Gio]) { Hold(Gio, G); }
	if (L != bWant[Set]) { Hold(Set, L); }
	const float At[] = { 4.9f, 13.6f, 14.8f };
	const int32 W[] = { SetLon, Loc, SetLon };
	if (TestStep < 3 && S > At[TestStep]) { Spell(W[TestStep]); ++TestStep; }
	if (FMath::Fmod(S, 1.f) < 0.034f && S > 0.f) { UE_LOG(LogDVK, Display, TEXT("PHEPTHU %.0f s: mau %.0f %.0f %.0f, gio %.1f %.1f, dien %.1f %.1f, loc %.1f nhiem %.1f, dinh set %.1f %.1f %.1f"), S, Dummies[0]->Health, Dummies[1]->Health, Dummies[2]->Health, Dummies[0]->Wind, Dummies[1]->Wind, Dummies[0]->Charge, Dummies[1]->Charge, LocT, LocE, Dummies[0]->Shock, Dummies[1]->Shock, Dummies[2]->Shock); }
	if (S > 20.5f)
	{
		UE_LOG(LogDVK, Display, TEXT("PHEPTHU tich dien %d, loc set %d, luc co loc set %.1f ms, lau nhat %.1f"), Combo[0], Combo[1], TestMs[0] / FMath::Max(1, TestN[0]), TestMax[0]);
		bTest = false;
		FPlatformMisc::RequestExit(false);
	}
}

/** -DVKPhepThuLon: lốc, sét lớn vào bù nhìn, sét lớn xuống đất, rồi ngắt chiêu bằng cách chạy. */
void UDVKPhep::SelfTestBig()
{
	APlayerController* PC = Cast<APlayerController>(K->GetController());
	const float S = Clock - 3.f + (Clock > 2.f ? TestSkip : 0.f);
	auto Look = [&](const FVector& At) { PC->SetControlRotation((At - PC->PlayerCameraManager->GetCameraLocation()).Rotation()); };
	if (Dummies.Num() < 3) { return; }
	const FRotationMatrix R(FRotator(0.f, K->GetActorRotation().Yaw, 0.f));
	if (S < 7.4f) { Look(Dummies[0]->GetActorLocation() + FVector(0, 0, 118.f + 170.f * Ss(1.2f, 2.f, S) * (1.f - Ss(6.f, 7.f, S)))); }
	else if (S < 10.5f) { Look(Dummies[1]->GetActorLocation() + FVector(0, 0, 100.f)); }
	else { Look(Dummies[2]->GetActorLocation() + FVector(0, 0, 4.f) - (Dummies[2]->GetActorLocation() - K->GetActorLocation()).GetSafeNormal2D() * 330.f); }
	if (Beam.Age > 0.f && S > 12.3f && S < 16.f) { PC->SetControlRotation(FRotator(-8.f, TestYaw + 55.f * Ss(0.f, 0.12f, Beam.Age), 0.f)); } // phát thứ hai: xoay máy nhìn ngang tia
	else { TestYaw = PC->GetControlRotation().Yaw; }
	const float At[] = { 0.2f, 8.f, 12.3f, 16.2f };
	const int32 W[] = { Loc, SetLon, SetLon, SetLon };
	if (TestStep < 4 && S > At[TestStep]) { Spell(W[TestStep]); ++TestStep; }
	if ((S > 2.6f && S < 3.3f) || S > 16.4f) { K->AddMovementInput(R.GetUnitAxis(EAxis::Y)); } // lần cuối: đang tụ thì chân phải bị giữ
	const double Now = FPlatformTime::Seconds();
	const int32 Ph = S > -1.f && S < 0.f ? 0 : S > 1.8f && S < 6.f ? 1 : S > 8.9f && S < 9.8f ? 2 : -1; // trước khi đánh, lúc có lốc, lúc có tia
	if (Ph >= 0 && TestLast > 0.) { TestMs[Ph] += (Now - TestLast) * 1000.; ++TestN[Ph]; TestMax[Ph] = FMath::Max(TestMax[Ph], (Now - TestLast) * 1000.); }
	TestLast = Now;
	if (S > 18.6f)
	{
		UE_LOG(LogDVK, Display, TEXT("PHEPTHU loc %d dinh %d, set lon %d dinh %d, bu nhin %.0f %.0f %.0f, con khoa chan %d"), BigShots[0], BigHits[0], BigShots[1], BigHits[1], Dummies[0]->Health, Dummies[1]->Health, Dummies[2]->Health, (int32)bRooted);
		for (int32 I = 0; I < 3; ++I) { UE_LOG(LogDVK, Display, TEXT("PHEPTHU nhip %d: %.1f ms, lau nhat %.1f ms, %d khung"), I, TestMs[I] / FMath::Max(1, TestN[I]), TestMax[I], TestN[I]); }
		bTest = false;
		FPlatformMisc::RequestExit(false);
	}
}

/** -DVKPhepThu: tự bắn theo kịch bản rồi thoát, để quay phim và kiểm số phát. */
void UDVKPhep::SelfTest()
{
	APlayerController* PC = Cast<APlayerController>(K->GetController());
	const float S = Clock - 3.f; // chờ cảnh tải xong
	const bool G = (S > 0.f && S < 2.f) || (S > 5.f && S < 7.f) || (S > 9.5f && S < 11.f), L = (S > 2.4f && S < 4.6f) || (S > 7.2f && S < 9.f);
	if (G != bWant[Gio]) { Hold(Gio, G); }
	if (L != bWant[Set]) { Hold(Set, L); }
	if (Dummies.Num() && S < 5.f) { PC->SetControlRotation((Dummies[0]->GetActorLocation() + FVector(0, 0, 118.f) - PC->PlayerCameraManager->GetCameraLocation()).Rotation()); }
	const FRotationMatrix R(FRotator(0.f, K->GetControlRotation().Yaw, 0.f));
	K->GetCharacterMovement()->MaxWalkSpeed = K->RunSpeed;
	if (S > 5.f && S < 7.f) { K->AddMovementInput(R.GetUnitAxis(EAxis::Y)); }                                       // chạy ngang
	else if (S > 7.f && S < 9.f) { K->AddMovementInput(R.GetUnitAxis(EAxis::X) * -1.f); }                            // chạy lùi
	else if (S > 9.f && S < 12.5f) { K->AddMovementInput(R.GetUnitAxis(EAxis::X) - R.GetUnitAxis(EAxis::Y) * 0.6f); } // chéo tới, rồi chạy không bắn
	if (S > 13.f)
	{
		UE_LOG(LogDVK, Display, TEXT("PHEPTHU gio ban %d trung %d, set ban %d trung %d, mau bu nhin %.0f"), Shots[0], Hits[0], Shots[1], Hits[1], Dummies.Num() ? Dummies[0]->Health : -1.f);
		bTest = false;
		FPlatformMisc::RequestExit(false);
	}
}
