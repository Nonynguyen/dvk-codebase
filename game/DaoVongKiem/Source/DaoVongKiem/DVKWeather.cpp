#include "DVKWeather.h"
#include "DVKWeatherView.h"
#include "DaoVongKiem.h"
#include "Camera/PlayerCameraManager.h"
#include "Components/AudioComponent.h"
#include "Components/DirectionalLightComponent.h"
#include "Components/ExponentialHeightFogComponent.h"
#include "Components/LocalLightComponent.h"
#include "Components/SceneCaptureComponent2D.h"
#include "Components/SkyLightComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/DirectionalLight.h"
#include "Engine/ExponentialHeightFog.h"
#include "Engine/SceneCapture2D.h"
#include "Engine/SkyLight.h"
#include "Engine/StaticMesh.h"
#include "Engine/StaticMeshActor.h"
#include "Engine/TextureRenderTarget2D.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "HAL/IConsoleManager.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/Material.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "SceneViewExtension.h"
#include "Sound/SoundBase.h"

namespace
{
	using FKind = FDVKWeatherKind;
	//                                                      mưa   gió   ướt   vũng  sương âm u  tối   sấm
	const FKind Kinds[] = {
		{ TEXT("goc"),   TEXT("Hiện tại"), { 0.f,  0.15f, 0.f,  0.f,  0.f,  0.f,  0.f,  0.f } },
		{ TEXT("phun"),  TEXT("Mưa phùn"), { 0.22f, 0.12f, 0.5f, 0.22f, 0.28f, 0.75f, 0.f, 0.f } },
		{ TEXT("dam"),   TEXT("Mưa dầm"),  { 0.62f, 0.3f, 0.9f, 0.6f, 0.22f, 1.f, 0.08f, 0.f } },
		{ TEXT("bao"),   TEXT("Bão"),      { 1.f, 0.95f, 1.f, 0.72f, 0.2f, 1.f, 0.3f, 0.7f } },
		{ TEXT("suong"), TEXT("Sương mù"), { 0.f, 0.12f, 0.42f, 0.2f, 1.f, 0.85f, 0.f, 0.f } },
		{ TEXT("tanh"),  TEXT("Tạnh mưa"), { 0.f, 0.2f, 0.85f, 0.68f, 0.12f, 0.08f, 0.f, 0.f } } };
	constexpr int32 NumKinds = UE_ARRAY_COUNT(Kinds);
	const float Pace[FKind::Num][2] = { { 3, 3 }, { 4, 4 }, { 7, 14 }, { 12, 18 }, { 6, 6 }, { 5, 5 }, { 5, 5 }, { 2, 1 } }; // giây để đi hết 0-1: lên, xuống
	constexpr float StrikeEvery = 10.f;
	constexpr float EyeWidth = 14000.f, EyeUp = 8000.f, EyeMove = 2500.f;
	const FVector2f WindDir = FVector2f(0.28f, 0.96f); // cỏ trong M_Foliage ngả về +Y
	const FName DomeNames[4] = { TEXT("Toi"), TEXT("Sang"), TEXT("Chan"), TEXT("Am") };
	const FLinearColor DomeCloudy[4] = { FLinearColor(0.040f, 0.045f, 0.053f), FLinearColor(0.105f, 0.114f, 0.128f), FLinearColor(0.13f, 0.14f, 0.152f), FLinearColor(0.f, 0.f, 0.f) };
	const FLinearColor DomeFlash[4] = { FLinearColor(0.f, 0.f, 0.f), FLinearColor(0.5f, 0.56f, 0.7f), FLinearColor(0.16f, 0.18f, 0.23f), FLinearColor(0.f, 0.f, 0.f) };

	// Phản chiếu dò theo màn hình bị nhân vật che khuất, để lại viền loang quanh người và một dải ở mép dưới. Lúc có thời tiết thì chỉ dùng cảnh của Lumen.
	void ScreenMirror(bool bOn)
	{
		if (IConsoleVariable* C = IConsoleManager::Get().FindConsoleVariable(TEXT("r.Lumen.Reflections.ScreenTraces")))
		{
			if (bOn) { C->Unset(ECVF_SetByCode); } else { C->Set(0, ECVF_SetByCode); }
		}
	}

	bool IsGrass(const UStaticMeshComponent* C)
	{
		const FString N = GetNameSafe(C->GetStaticMesh());
		return N.StartsWith(TEXT("SM_Grass_")) || N.StartsWith(TEXT("SM_Fern_")) || N.StartsWith(TEXT("SM_Bush_"));
	}
	USoundBase* LoadSound(const TCHAR* Name) { return LoadObject<USoundBase>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Audio/%s.%s"), Name, Name), nullptr, LOAD_NoWarn | LOAD_Quiet); }

	FAutoConsoleCommandWithWorldAndArgs CmdKind(TEXT("dvk.ThoiTiet"), TEXT("dvk.ThoiTiet <goc|phun|dam|bao|suong|tanh> [1: doi ngay]"),
		FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& A, UWorld* W)
	{
		UDVKWeather* S = W ? W->GetSubsystem<UDVKWeather>() : nullptr;
		const int32 I = A.Num() ? UDVKWeather::Find(A[0]) : INDEX_NONE;
		if (S && I != INDEX_NONE) { S->Set(I, A.Num() > 1 && A[1] == TEXT("1")); }
	}));
	FAutoConsoleCommandWithWorldAndArgs CmdFlash(TEXT("dvk.Set"), TEXT("dvk.Set: danh mot tia. dvk.Set 1: giu chop de chup anh, 0: thoi"),
		FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& A, UWorld* W)
	{
		if (UDVKWeather* S = W ? W->GetSubsystem<UDVKWeather>() : nullptr) { S->HoldFlash = A.Num() ? FCString::Atof(*A[0]) : 0.f; if (!A.Num() || S->HoldFlash > 0.f) { S->Strike(); } }
	}));
}

int32 UDVKWeather::Find(const FString& Key)
{
	for (int32 I = 0; I < NumKinds; ++I) { if (Key == Kinds[I].Key) { return I; } }
	return INDEX_NONE;
}
const TCHAR* UDVKWeather::Label() const { return Kinds[Kind].Label; }
TStatId UDVKWeather::GetStatId() const { RETURN_QUICK_DECLARE_CYCLE_STAT(UDVKWeather, STATGROUP_Tickables); }
void UDVKWeather::Next() { Set((Kind + 1) % NumKinds); }

void UDVKWeather::Set(int32 Index, bool bNow)
{
	if (!FMath::IsWithin(Index, 0, NumKinds) || GetWorld()->GetNetMode() == NM_DedicatedServer) { return; }
	Kind = Index;
	UE_LOG(LogDVK, Display, TEXT("Thoi tiet: %s"), Kinds[Kind].Key);
	if (Kind != 0 || bAwake) { Grab(); bAwake = true; ScreenMirror(false); }
	NextStrike = FMath::Min(NextStrike, 3.f);
	if (bNow) { FMemory::Memcpy(V, Kinds[Kind].V, sizeof(V)); }
}

void UDVKWeather::OnWorldBeginPlay(UWorld& World)
{
	Super::OnWorldBeginPlay(World);
	FMemory::Memcpy(V, Kinds[0].V, sizeof(V));
	FString Key;
	if (FParse::Value(FCommandLine::Get(), TEXT("DVKThoiTiet="), Key) && Find(Key) != INDEX_NONE) { Set(Find(Key), true); }
}

void UDVKWeather::Deinitialize()
{
	if (bAwake) { ScreenMirror(true); }
	Draw.Reset();
	Super::Deinitialize();
}

void UDVKWeather::Grab()
{
	if (bGrabbed) { return; }
	bGrabbed = true;
	UWorld* W = GetWorld();
	for (TActorIterator<ADirectionalLight> It(W); It; ++It) { Sun = Cast<UDirectionalLightComponent>(It->GetLightComponent()); break; }
	for (TActorIterator<ASkyLight> It(W); It; ++It) { Sky = It->GetLightComponent(); break; }
	for (TActorIterator<AExponentialHeightFog> It(W); It; ++It) { Fog = It->GetComponent(); break; }
	TMap<UMaterialInterface*, UMaterialInstanceDynamic*> Made;
	TArray<UPrimitiveComponent*> Grass;
	for (TActorIterator<AActor> It(W); It; ++It)
	{
		if (It->ActorHasTag(TEXT("VomTroi")))
		{
			UStaticMeshComponent* C = It->FindComponentByClass<UStaticMeshComponent>();
			Dome = C ? C->CreateDynamicMaterialInstance(0) : nullptr;
			continue;
		}
		TInlineComponentArray<UStaticMeshComponent*> Meshes(*It);
		for (UStaticMeshComponent* C : Meshes)
		{
			if (IsGrass(C)) { Grass.Add(C); }
			for (int32 I = 0; I < C->GetNumMaterials(); ++I)
			{
				UMaterialInterface* M = C->GetMaterial(I);
				float D = 0.f;
				const FString Root = M && M->GetMaterial() ? M->GetMaterial()->GetName() : FString();
				if ((Root != TEXT("M_Foliage") && Root != TEXT("M_NatureBark")) || !M->GetScalarParameterValue(FHashedMaterialParameterInfo(TEXT("D")), D) || D <= 0.f) { continue; }
				UMaterialInstanceDynamic*& N = Made.FindOrAdd(M);
				if (!N) { N = UMaterialInstanceDynamic::Create(M, this); Leaves.Add(N); LeafSway.Add(D); }
				C->SetMaterial(I, N);
			}
		}
	}
	if (Sun) { Base.Sun = Sun->Intensity; }
	for (TActorIterator<AActor> It(W); It; ++It)
	{
		if (!It->ActorHasTag(TEXT("DVKSangTroi"))) { continue; }
		if (ULocalLightComponent* L = It->FindComponentByClass<ULocalLightComponent>()) { SkyHoles.Add(L); SkyHoleBase.Add(L->Intensity); }
	}
	if (Sky) { Base.Sky = Sky->Intensity; Base.SkyColor = FLinearColor(Sky->LightColor); }
	if (Fog) { Base.FogDensity = Fog->FogDensity; Base.FogFall = Fog->FogHeightFalloff; Base.FogGlow = Fog->VolumetricFogEmissive; Base.FogColor = Fog->FogInscatteringLuminance; Base.FogSun = Fog->DirectionalInscatteringLuminance; }
	if (Dome) { for (int32 I = 0; I < 4; ++I) { Dome->GetVectorParameterValue(FHashedMaterialParameterInfo(DomeNames[I]), Base.Dome[I]); } }

	FActorSpawnParameters P;
	P.ObjectFlags |= RF_Transient;
	if (ADirectionalLight* L = W->SpawnActor<ADirectionalLight>(P))
	{
		FlashLight = Cast<UDirectionalLightComponent>(L->GetLightComponent());
		FlashLight->SetMobility(EComponentMobility::Movable);
		FlashLight->SetAtmosphereSunLight(false);
		FlashLight->SetForwardShadingPriority(-1);
		FlashLight->SetLightColor(FLinearColor(FColor(176, 200, 255)));
		FlashLight->SetLightSourceAngle(0.6f);
		FlashLight->SetIntensity(0.f);
		FlashLight->SetVisibility(false);
	}
	if (ASceneCapture2D* C = W->SpawnActor<ASceneCapture2D>(P))
	{
		EyeMap = NewObject<UTextureRenderTarget2D>(this);
		EyeMap->RenderTargetFormat = RTF_R32f;
		EyeMap->ClearColor = FLinearColor::Black;
		EyeMap->InitAutoFormat(1024, 1024);
		EyeMap->UpdateResourceImmediate(true);
		Eye = C->GetCaptureComponent2D();
		Eye->bCaptureEveryFrame = Eye->bCaptureOnMovement = false;
		Eye->CaptureSource = SCS_SceneDepth;
		Eye->ProjectionType = ECameraProjectionMode::Orthographic;
		Eye->OrthoWidth = EyeWidth;
		Eye->TextureTarget = EyeMap;
		FEngineShowFlags& F = Eye->ShowFlags;
		F.SetSkeletalMeshes(false); F.SetLighting(false); F.SetDynamicShadows(false); F.SetGlobalIllumination(false); F.SetFog(false); F.SetPostProcessing(false); F.SetAtmosphere(false); F.SetTranslucency(false);
		for (UPrimitiveComponent* G : Grass) { Eye->HideComponent(G); }
	}
	RainBed = UGameplayStatics::CreateSound2D(this, LoadSound(TEXT("AMB_Mua_Loop")), 1.f, 1.f, 0.f, nullptr, false, false);
	WindBed = UGameplayStatics::CreateSound2D(this, LoadSound(TEXT("AMB_GioBao_Loop")), 1.f, 1.f, 0.f, nullptr, false, false);
	for (UAudioComponent* C : { RainBed.Get(), WindBed.Get() }) { if (C) { C->SetVolumeMultiplier(0.f); C->Play(); } }
	for (const TCHAR* N : { TEXT("SFX_Sam_01"), TEXT("SFX_Sam_02"), TEXT("SFX_Sam_03") }) { if (USoundBase* S = LoadSound(N)) { Thunders.Add(S); } }
	Draw = FSceneViewExtensions::NewExtension<FDVKWeatherView>(W);
	UE_LOG(LogDVK, Display, TEXT("Thoi tiet san sang: nang %d, troi %d, suong %d, vom %d, vat lieu gio %d, co an %d, sam %d, mua %d"), Sun != nullptr, Sky != nullptr, Fog != nullptr, Dome != nullptr, Leaves.Num(), Grass.Num(), Thunders.Num(), RainBed != nullptr);
}

void UDVKWeather::Strike()
{
	const APlayerCameraManager* Cam = UGameplayStatics::GetPlayerCameraManager(this, 0);
	SinceStrike = 0.f;
	StrikePower = 0.45f + 0.55f * V[FKind::Storm];
	BoltYaw = FMath::UnwindRadians(FMath::DegreesToRadians(Cam ? Cam->GetCameraRotation().Yaw : 0.f) + FMath::FRandRange(-0.5f, 0.5f));
	BoltSeed = FMath::FRandRange(0.f, 90.f);
	Thunder = FMath::FRandRange(0.6f, 2.f);
	UE_LOG(LogDVK, Display, TEXT("Thoi tiet: set danh, giay %.2f"), GetWorld()->GetTimeSeconds());
}

void UDVKWeather::FindMovers()
{
	bMovers = true;
	for (TActorIterator<AActor> It(GetWorld()); It; ++It)
	{
		if (It->ActorHasTag(TEXT("DVKDungDua"))) { Swinging.Add(*It); SwingBase.Add(It->GetActorQuat()); }
		if (It->ActorHasTag(TEXT("DVKLua")))
		{
			if (ULocalLightComponent* L = It->FindComponentByClass<ULocalLightComponent>()) { Braziers.Add(L); BrazierBase.Add(L->Intensity); }
		}
	}
	UE_LOG(LogDVK, Display, TEXT("Lau dai: %d xac dung dua, %d den lua"), Swinging.Num(), Braziers.Num());
}

void UDVKWeather::Swing()
{
	const APlayerCameraManager* Cam = UGameplayStatics::GetPlayerCameraManager(this, 0);
	if (!Cam) { return; }
	const FVector From = Cam->GetCameraLocation();
	const double T = GetWorld()->GetTimeSeconds();
	const float Amp = 1.6f + 6.f * V[FKind::Wind]; // độ; trời lặng vẫn đung đưa nhẹ
	for (int32 I = 0; I < Swinging.Num(); ++I)
	{
		AActor* A = Swinging[I];
		if (!A || FVector::DistSquared(From, A->GetActorLocation()) > FMath::Square(9000.0)) { continue; }
		const double P = I * 2.39; // con lắc dài khoảng 3 m: chu kỳ khoảng 3,5 s
		const float X = Amp * (FMath::Sin(T * 1.79 + P) * (0.65f + 0.35f * FMath::Sin(T * 0.23 + P)) + 0.5f * V[FKind::Wind]);
		const float Y = 0.45f * Amp * FMath::Sin(T * 1.71 + P * 1.7);
		const float Twist = 7.f * FMath::Sin(T * 0.41 + P);
		A->SetActorRotation(FRotator(X, 0.f, Y).Quaternion() * FRotator(0.f, Twist, 0.f).Quaternion() * SwingBase[I]);
	}
}

void UDVKWeather::Flicker()
{
	const APlayerCameraManager* Cam = UGameplayStatics::GetPlayerCameraManager(this, 0);
	if (!Cam) { return; }
	const FVector Look = Cam->GetCameraLocation();
	const double T = GetWorld()->GetTimeSeconds();
	for (int32 I = 0; I < Braziers.Num(); ++I)
	{
		ULocalLightComponent* L = Braziers[I];
		if (!L || FVector::DistSquared(Look, L->GetComponentLocation()) > FMath::Square(4500.0)) { continue; }
		const float P = I * 17.3f;
		L->SetIntensity(BrazierBase[I] * (1.f + 0.16f * FMath::PerlinNoise1D((float)FMath::Fmod(T * 2.3, 256.0) + P) + 0.14f * FMath::PerlinNoise1D((float)FMath::Fmod(T * 7.9, 256.0) + P * 1.7f)));
	}
}

void UDVKWeather::Light()
{
	const float Cloud = V[FKind::Cloud], Mist = V[FKind::Fog] * (1.f - 0.85f * CoverNow);
	if (Sun) { Sun->SetIntensity(Base.Sun * (1.f - Cloud)); }
	for (int32 I = 0; I < SkyHoles.Num(); ++I) { if (SkyHoles[I]) { SkyHoles[I]->SetIntensity(SkyHoleBase[I] * (1.f - 0.5f * Cloud + 1.2f * Flash)); } }
	if (Sky)
	{
		Sky->SetIntensity(FMath::Lerp(Base.Sky, 5.2f, Cloud));
		Sky->SetLightColor(FMath::Lerp(Base.SkyColor, FLinearColor(FColor(205, 218, 235)), Cloud));
	}
	if (Dome) { for (int32 I = 0; I < 4; ++I) { Dome->SetVectorParameterValue(DomeNames[I], FMath::Lerp(Base.Dome[I], DomeCloudy[I], Cloud) + DomeFlash[I] * Flash); } }
	if (Fog)
	{
		Fog->SetFogDensity(Base.FogDensity + 0.42f * Mist);
		Fog->SetFogHeightFalloff(FMath::Lerp(Base.FogFall, 0.55f, FMath::Min(1.f, Mist * 3.f)));
		Fog->SetFogInscatteringColor(FMath::Lerp(Base.FogColor, FLinearColor(0.062f, 0.068f, 0.076f), Cloud) + FLinearColor(0.12f, 0.14f, 0.18f) * Flash);
		Fog->SetDirectionalInscatteringColor(Base.FogSun * (1.f - Cloud));
		Fog->SetVolumetricFogEmissive(Base.FogGlow + FLinearColor(0.10f, 0.11f, 0.125f) * (Mist * Mist));
	}
	if (FlashLight)
	{
		const bool bOn = Flash > 0.f;
		if (bOn) { FlashLight->SetWorldRotation(FRotator(-52.f, FMath::RadiansToDegrees(BoltYaw) + 180.f, 0.f)); FlashLight->SetIntensity(9.f * Flash); }
		if (FlashLight->IsVisible() != bOn) { FlashLight->SetVisibility(bOn); }
	}
	const float Sway = 1.f + 3.2f * (Gust - Kinds[0].V[FKind::Wind]);
	for (int32 I = 0; I < Leaves.Num(); ++I) { Leaves[I]->SetScalarParameterValue(TEXT("D"), LeafSway[I] * (bAwake ? FMath::Max(0.6f, Sway) : 1.f)); }
	if (Draw) { Draw->Cloud = Cloud; Draw->Indoor = CoverNow; Draw->Dim = FMath::Log2(FMath::Max(0.1f, 1.f - V[FKind::Dark])); }
}

void UDVKWeather::Shelter()
{
	const APawn* P = UGameplayStatics::GetPlayerPawn(this, 0);
	if (!Eye || !P) { return; }
	const FVector At = P->GetActorLocation();
	if (bSeen && FVector::DistSquared2D(At, EyeAt) < FMath::Square(EyeMove) && FMath::Abs(At.Z + EyeUp - EyeAt.Z) < EyeUp * 0.4f) { return; }
	bSeen = true;
	EyeAt = At + FVector(0, 0, EyeUp);
	Eye->HiddenActors.Reset();
	Eye->HiddenActors.Add(const_cast<APawn*>(P));
	TArray<AActor*> Worn;
	P->GetAttachedActors(Worn);
	for (AActor* A : Worn) { Eye->HiddenActors.Add(A); }
	Eye->SetWorldLocationAndRotation(EyeAt, FRotator(-90.f, 0.f, 0.f));
	Eye->CaptureScene();
}

void UDVKWeather::Sound(float Dt)
{
	if ((NextTrace -= Dt) < 0.f)
	{
		NextTrace = 0.3f;
		if (const APawn* P = UGameplayStatics::GetPlayerPawn(this, 0))
		{
			FHitResult Hit;
			FCollisionQueryParams Q(SCENE_QUERY_STAT(DVKWeatherRoof), false, P);
			const FVector A = P->GetActorLocation() + FVector(0, 0, 60);
			const bool bHit = GetWorld()->LineTraceSingleByChannel(Hit, A, A + FVector(0, 0, 2500), ECC_Visibility, Q);
			const UStaticMeshComponent* Roof = Cast<UStaticMeshComponent>(Hit.GetComponent());
			Cover = bHit && Roof && !GetNameSafe(Roof->GetStaticMesh()).StartsWith(TEXT("SM_Tree")) ? 1.f : 0.f; // cành cây không phải mái
		}
	}
	CoverNow = FMath::FInterpTo(CoverNow, Cover, Dt, 2.f);
	const float R = V[FKind::Rain];
	auto Level = [this](UAudioComponent* C, float Vol, float Low)
	{
		if (!C) { return; }
		C->SetVolumeMultiplier(Vol);
		C->SetLowPassFilterEnabled(CoverNow > 0.02f);
		C->SetLowPassFilterFrequency(FMath::Lerp(18000.f, Low, FMath::Sqrt(CoverNow)));
	};
	Level(RainBed, FMath::Sqrt(R) * FMath::Lerp(1.f, 0.55f, CoverNow), 1800.f);
	Level(WindBed, FMath::Clamp((Gust - 0.2f) * 1.1f, 0.f, 1.2f) * FMath::Lerp(1.f, 0.6f, CoverNow), 900.f);
	if (Thunder >= 0.f && (Thunder -= Dt) < 0.f && Thunders.Num()) { UGameplayStatics::PlaySound2D(this, Thunders[FMath::RandHelper(Thunders.Num())], StrikePower * FMath::FRandRange(0.8f, 1.f), FMath::FRandRange(0.9f, 1.08f)); }
}

void UDVKWeather::Tick(float Dt)
{
	Super::Tick(Dt);
	if (!bMovers) { FindMovers(); } // không chờ đổi thời tiết như Grab
	Swing();
	Flicker();
	if (!bAwake) { return; }
	Clock = FMath::Fmod(Clock + Dt, 600.f);
	bool bMoving = false;
	for (int32 I = 0; I < FKind::Num; ++I)
	{
		const float To = Kinds[Kind].V[I];
		V[I] = FMath::FInterpConstantTo(V[I], To, Dt, 1.f / Pace[I][To > V[I] ? 0 : 1]);
		bMoving |= V[I] != To;
	}
	if (V[FKind::Storm] > 0.02f && (NextStrike -= Dt) < 0.f) { NextStrike += StrikeEvery; Strike(); }
	const double T = GetWorld()->GetTimeSeconds();
	Gust = V[FKind::Wind] * (1.f + 0.3f * FMath::Sin(T * 0.9) * FMath::Sin(T * 0.37));
	GustRun = FMath::Fmod(GustRun + (60.f + 820.f * Gust) * Dt, 1e5f);
	Drift = FMath::Fmod(Drift + (1.f + 1.5f * Gust) * Dt, 1e4f);

	SinceStrike += Dt;
	const float Pulse[4][2] = { { 0.f, 0.55f * StrikePower }, { 0.09f, 0.12f }, { 0.15f, StrikePower }, { 0.42f, 0.3f * StrikePower } };
	Flash = 0.f;
	for (const auto& P : Pulse) { if (SinceStrike >= P[0]) { Flash = FMath::Max(Flash, P[1] * FMath::Exp(-9.f * (SinceStrike - P[0]))); } }
	if (Flash < 0.004f) { Flash = 0.f; }
	if (HoldFlash > 0.f) { Flash = HoldFlash; }

	const bool bRest = Kind == 0 && !bMoving && Flash == 0.f && Thunder < 0.f;
	if (bRest) { bAwake = false; ScreenMirror(true); } // ghi nốt đúng giá trị gốc rồi nghỉ
	Light();
	Sound(Dt);
	FDVKWeatherFrame F;
	if (!bRest)
	{
		F.Rain = V[FKind::Rain]; F.Wind = Gust; F.Wet = V[FKind::Wet]; F.Puddle = V[FKind::Puddle];
		F.Time = Clock; F.Gust = GustRun; F.Drift = Drift; F.WindDir = WindDir; F.Indoor = CoverNow;
		F.Bolt = FVector4f(BoltYaw, BoltSeed, Flash > 0.1f ? Flash * 1.4f : 0.f, Flash);
		if (F.Rain > 0.f || F.Wets()) { Shelter(); }
		if (const APawn* P = UGameplayStatics::GetPlayerPawn(this, 0)) { F.Feet = FVector3f(P->GetActorLocation() - FVector(0, 0, P->GetSimpleCollisionHalfHeight())); }
		F.TopCenter = FVector3f(EyeAt); F.TopWidth = bSeen ? EyeWidth : 0.f;
	}
	if (Draw) { Draw->Push(F, bSeen && EyeMap ? EyeMap->GetResource() : nullptr); }
}
