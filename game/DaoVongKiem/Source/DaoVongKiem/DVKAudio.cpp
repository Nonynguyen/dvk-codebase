#include "DVKAudio.h"
#include "DVKAudioLog.h"
#include "DVKKnight.h"
#include "DVKAnimInstance.h"
#include "DaoVongKiem.h"
#include "Animation/AnimMontage.h"
#include "Animation/AnimSequence.h"
#include "Components/AudioComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/MaterialInterface.h"
#include "PhysicalMaterials/PhysicalMaterial.h"
#include "Sound/SoundBase.h"

struct FDVKCue { const TCHAR* Clip; const TCHAR* Group; float Start; float Peak; float Volume; bool bLegs; };
struct FDVKZone { float X, Y; float Bed[4]; const TCHAR* Ground; };
#include "DVKAudioTable.inl"
#include "DVKGroundMap.inl"
#include "DVKLangGround.inl"

namespace
{
	const FName BedNames[4] = { TEXT("nen_song"), TEXT("nen_gio"), TEXT("nen_la"), TEXT("nen_giot") };
	// Tư thế đọc được ở đây là của khung trước, và mốc chỉ bắt được ở đầu khung: gọi sớm chừng một khung để âm không ra sau hình.
	constexpr float Lead = 0.03f;
	bool IsWhoosh(FName G) { return G == TEXT("kiem_vut_nhe") || G == TEXT("kiem_vut_manh"); }
}

FDVKAudio::FDVKAudio(ADVKKnight* InKnight) : K(InKnight)
{
	static const TCHAR* Names[][2] = { DVK_AUDIO_NAMES };
	int32 Missing = 0;
	for (const auto& N : Names)
	{
		USoundBase* S = LoadObject<USoundBase>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Audio/%s.%s"), N[1], N[1]), nullptr, LOAD_NoWarn | LOAD_Quiet);
		if (S) { Sounds.FindOrAdd(N[0]).Add(S); } else { ++Missing; }
	}
	UE_LOG(LogDVK, Display, TEXT("Am thanh: %d tep, thieu %d"), (int32)UE_ARRAY_COUNT(Names) - Missing, Missing);
	for (const FName& B : BedNames)
	{
		const TArray<TObjectPtr<USoundBase>>* L = Sounds.Find(B);
		UAudioComponent* C = L ? UGameplayStatics::CreateSound2D(K, (*L)[0], 1.f, 1.f, 0.f, nullptr, false, false) : nullptr;
		if (C) { C->SetVolumeMultiplier(0.f); C->Play(FMath::FRandRange(0.f, 20.f)); } // không để bốn nền cùng vào từ giây 0
		Beds.Add(C);
	}
	for (const ANSICHAR* Row : GDVKGroundRows)
	{
		if (!*Row) { const int32 P = GroundMap.Num() - GDVKGroundW; GroundMap.AddUninitialized(GDVKGroundW); FMemory::Memcpy(GroundMap.GetData() + P + GDVKGroundW, GroundMap.GetData() + P, GDVKGroundW); continue; }
		while (*Row) { const ANSICHAR T = *Row++; int32 N = 0; while (*Row >= '0' && *Row <= '9') { N = N * 10 + (*Row++ - '0'); } while (N-- > 0) { GroundMap.Add(T); } }
	}
	check(GroundMap.Num() == GDVKGroundW * (int32)UE_ARRAY_COUNT(GDVKGroundRows));
	Log = FDVKAudioLog::Make(K, { BedLevel, &Whooshes, &Footsteps });
}

FDVKAudio::~FDVKAudio()
{
	Log.Reset(); // lưu bản ghi trước khi tắt các nền
	for (UAudioComponent* C : Beds) { if (IsValid(C)) { C->Stop(); } }
}

void FDVKAudio::AddReferencedObjects(FReferenceCollector& C)
{
	for (auto& P : Sounds) { C.AddReferencedObjects(P.Value); }
	C.AddReferencedObjects(Beds);
	C.AddReferencedObject(Whoosh);
}

void FDVKAudio::Tick(float Dt)
{
	TickBeds(Dt);
	UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(K->GetMesh()->GetAnimInstance());
	if (!AI) { return; }

	// Montage toàn thân. Đọc vị trí thay cho AnimNotify vì tiếng vút phải bắt đầu trước đỉnh chém 0,12 đến 0,17 s.
	if (UAnimMontage* M = AI->GetCurrentActiveMontage(); M && M != Cur.Get()) { CutWhoosh(); Cur = M; CurPos = FMath::Max(AI->Montage_GetPosition(M) - 1.5f * Dt, -0.001f); }
	bool bBody = false;
	if (UAnimMontage* M = Cur.Get())
	{
		const FAnimMontageInstance* I = AI->GetInstanceForMontage(M);
		// Dừng khi còn xa cuối clip là bị ngắt; dừng ở đoạn trộn ra cuối clip thì vẫn phát nốt.
		if (!I || (I->IsStopped() && I->GetPosition() < M->GetPlayLength() - 0.2f)) { CutWhoosh(); Cur.Reset(); }
		else
		{
			bBody = true;
			const UAnimSequenceBase* Seq = M->SlotAnimTracks.Num() && M->SlotAnimTracks[0].AnimTrack.AnimSegments.Num() ? M->SlotAnimTracks[0].AnimTrack.AnimSegments[0].GetAnimReference().Get() : nullptr;
			if (Seq) { TickClip(Seq->GetFName(), CurPos, I->GetPosition() + Lead, false); }
			CurPos = I->GetPosition() + Lead;
		}
	}
	// Đòn chém phủ thân trên khi đang đi, chạy.
	if (AI->Upper)
	{
		if (!bUpper || AI->UpperTime + Lead < UpperPos) { UpperPos = -0.001f; }
		if (AI->UpperTime - UpperPos < 0.25f) { TickClip(AI->Upper->GetFName(), UpperPos, AI->UpperTime + Lead, true); } // FadeUpper đẩy thẳng tới cuối clip: không phát dồn các mốc bị bỏ qua
		UpperPos = AI->UpperTime + Lead;
	}
	bUpper = AI->Upper != nullptr;

	if (bBody) { SeenSteps = AI->StepCount; } else { TickSteps(); }
}

void FDVKAudio::TickClip(FName Clip, float From, float To, bool bUpperOnly)
{
	for (const FDVKCue& Q : GDVKCues)
	{
		if (Q.Start <= From || Q.Start > To || (bUpperOnly && Q.bLegs) || Clip != Q.Clip) { continue; }
		const FName G(Q.Group);
		Src = Clip;
		if (G == TEXT("buoc")) { Step(Q.Volume); continue; }
		const bool bSword = G.ToString().StartsWith(TEXT("kiem_"));
		UAudioComponent* C = Play(G, bSword ? K->GetSword()->GetComponentLocation() : K->GetMesh()->GetComponentLocation() + FVector(0, 0, Q.bLegs ? 10.f : 110.f), Q.Volume, bSword ? K->GetSword() : nullptr);
		if (IsWhoosh(G)) { ++Whooshes; Whoosh = C; WhooshPeak = Q.Peak; }
	}
	if (Whoosh && To - Lead >= WhooshPeak) { Whoosh = nullptr; } // đã qua đỉnh chém: để tiếng tự hết
}

void FDVKAudio::CutWhoosh()
{
	if (IsValid(Whoosh))
	{
		if (Log) { Log->Event(TEXT("cat_vut"), GetNameSafe(Whoosh->Sound), Src, K->GetSword()->GetComponentLocation(), 0.f, 1.f, FString(), Zone(K->GetActorLocation())); }
		Whoosh->FadeOut(0.03f, 0.f); --Whooshes;
	}
	Whoosh = nullptr;
}

void FDVKAudio::TickSteps()
{
	const UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(K->GetMesh()->GetAnimInstance());
	if (AI->StepCount == SeenSteps) { return; }
	SeenSteps = AI->StepCount;
	const float Sp = K->GetVelocity().Size2D();
	if (Sp < 40.f) { return; } // đang dừng hẳn: không bước lặp
	Src = Sp > 0.5f * (K->WalkSpeed + K->RunSpeed) ? TEXT("AS_Run") : TEXT("AS_Walk");
	const float A = FMath::Clamp((Sp - K->WalkSpeed) / FMath::Max(K->RunSpeed - K->WalkSpeed, 1.f), 0.f, 1.f);
	Step(FMath::Lerp(0.8f, 1.f, A));
	const FVector Hip = K->GetMesh()->GetComponentLocation() + FVector(0, 0, 100.f);
	Play(TEXT("giap_xich"), Hip, FMath::Lerp(0.45f, 0.8f, A));
	Play(TEXT("vay"), Hip, FMath::Lerp(0.5f, 0.8f, A));
}

void FDVKAudio::Step(float Volume)
{
	const double Now = K->GetWorld()->GetTimeSeconds();
	if (Now - LastStep < 0.15) { return; } // hai nguồn cùng báo một lần đặt chân
	LastStep = Now;
	const FVector L = K->GetMesh()->GetSocketLocation(TEXT("ball_l")), R = K->GetMesh()->GetSocketLocation(TEXT("ball_r"));
	const FVector Foot = L.Z < R.Z ? L : R;
	FString Why;
	const FName G = Surface(Foot, Why);
	Ground = G.ToString() + TEXT(":") + Why;
	Play(G, Foot, Volume);
	Ground.Reset();
	++Footsteps;
}

int32 FDVKAudio::Zone(const FVector& At)
{
	int32 N = 0; float Best = MAX_flt;
	for (int32 I = 0; I < (int32)UE_ARRAY_COUNT(GDVKZones); ++I)
	{
		const float D = FMath::Square(At.X - GDVKZones[I].X) + FMath::Square(At.Y - GDVKZones[I].Y);
		if (D < Best) { Best = D; N = I; }
	}
	return N;
}

FName FDVKAudio::GroundAt(const FVector& Foot) const
{
	const int32 X = FMath::FloorToInt32(Foot.X / 100.0) - GDVKGroundX0, Y = FMath::FloorToInt32(Foot.Y / 100.0) - GDVKGroundY0;
	const ANSICHAR T = X >= 0 && Y >= 0 && Y < GDVKGroundW && X < GroundMap.Num() / GDVKGroundW ? GroundMap[X * GDVKGroundW + Y] : 'd';
	return T == 'c' ? FName(TEXT("buoc_co")) : T == 'a' ? FName(TEXT("buoc_da")) : FName(TEXT("buoc_dat"));
}

FName FDVKAudio::Surface(const FVector& Foot, FString& Why) const
{
	FHitResult H;
	FCollisionQueryParams P(SCENE_QUERY_STAT(DVKStep), true, K);
	P.bReturnPhysicalMaterial = true;
	P.bReturnFaceIndex = true;
	if (!K->GetWorld()->LineTraceSingleByChannel(H, Foot + FVector(0, 0, 40.f), Foot - FVector(0, 0, 40.f), ECC_Visibility, P)) { Why = TEXT("khong_cham"); return GroundAt(Foot); }
	const UStaticMeshComponent* C = Cast<UStaticMeshComponent>(H.GetComponent());
	const FString N = C && C->GetStaticMesh() ? C->GetStaticMesh()->GetName() : FString();
	Why = N;
	switch (UPhysicalMaterial::DetermineSurfaceType(H.PhysMaterial.Get()))
	{
	case SurfaceType1: return TEXT("buoc_dat");
	case SurfaceType2: return TEXT("buoc_da");
	case SurfaceType3: return TEXT("buoc_co");
	default: break;
	}
	// Chưa gán Physical Material: đảo theo lớp vật liệu nhìn thấy, rễ và gốc cây là đất, còn lại (thành, đá) là đá.
	if (N.StartsWith(TEXT("SM_Lang")))
	{
		// Nhà làng: theo vật liệu của mặt đang đứng.
		int32 Section = 0;
		const UMaterialInterface* M = C->GetMaterialFromCollisionFaceIndex(H.FaceIndex, Section);
		const FString V = M ? M->GetName() : FString();
		Why += TEXT("/") + V;
		if (V.Contains(TEXT("VanGo")) || V.Contains(TEXT("GoDam")) || V.Contains(TEXT("GoChay")) || N.Contains(TEXT("CauTau"))) { return TEXT("buoc_go"); }
		if (V.Contains(TEXT("BunTro")) || V.Contains(TEXT("Rom"))) { return TEXT("buoc_dat"); }
		return V.Contains(TEXT("DaLat")) ? FName(TEXT("buoc_lat")) : FName(TEXT("buoc_da"));
	}
	if (N.Contains(TEXT("Terrain")))
	{
		for (const auto& S : GDVKPaved) { if (FMath::Square(Foot.X - S[0]) + FMath::Square(Foot.Y - S[1]) < FMath::Square(S[2])) { Why += TEXT("/pho"); return TEXT("buoc_lat"); } }
		return GroundAt(Foot);
	}
	return N.Contains(TEXT("Root")) || N.Contains(TEXT("Tree")) || N.Contains(TEXT("Moss")) ? FName(TEXT("buoc_dat")) : FName(TEXT("buoc_da"));
}

UAudioComponent* FDVKAudio::Play(FName Group, const FVector& At, float Volume, USceneComponent* Attach)
{
	const TArray<TObjectPtr<USoundBase>>* L = Sounds.Find(Group);
	if (!L) { return nullptr; }
	int32& Prev = Last.FindOrAdd(Group, -1);
	int32 I = FMath::RandHelper(L->Num());
	if (I == Prev && L->Num() > 1) { I = (I + 1 + FMath::RandHelper(L->Num() - 1)) % L->Num(); } // không lặp biến thể vừa phát
	Prev = I;
	const float Pitch = FMath::FRandRange(0.96f, 1.04f), Vol = Volume * FMath::FRandRange(0.88f, 1.f);
	if (Log) { Log->Event(TEXT("am"), (*L)[I]->GetName(), Src, At, Vol, Pitch, Ground, Zone(K->GetActorLocation())); }
	UE_LOG(LogDVK, Verbose, TEXT("Am %s x%.2f luc %.3f"), *(*L)[I]->GetName(), Vol, K->GetWorld()->GetTimeSeconds());
	return Attach ? UGameplayStatics::SpawnSoundAttached((*L)[I], Attach, NAME_None, FVector::ZeroVector, EAttachLocation::KeepRelativeOffset, false, Vol, Pitch)
		: UGameplayStatics::SpawnSoundAtLocation(K, (*L)[I], At, FRotator::ZeroRotator, Vol, Pitch);
}

void FDVKAudio::TickBeds(float Dt)
{
	const FVector P = K->GetActorLocation();
	double Sum = 0.0, W[4] = { 0, 0, 0, 0 };
	for (const FDVKZone& Z : GDVKZones)
	{
		// Nghịch đảo khoảng cách bậc 4, làm mềm trong 3 m: đổi dần, đi xuôi hay ngược như nhau.
		const double D2 = FMath::Square(P.X - Z.X) + FMath::Square(P.Y - Z.Y) + 300.0 * 300.0, G = 1.0 / (D2 * D2);
		Sum += G;
		for (int32 I = 0; I < 4; ++I) { W[I] += G * Z.Bed[I]; }
	}
	for (int32 I = 0; I < 4; ++I)
	{
		BedLevel[I] = FMath::FInterpTo(BedLevel[I], (float)(W[I] / Sum), Dt, 1.2f); // từ 0 lên khi vào game
		if (IsValid(Beds[I])) { Beds[I]->SetVolumeMultiplier(BedLevel[I]); }
	}
}
