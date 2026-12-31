// Mode phép, hai chiêu lớn: Q lốc xoáy, E sét lớn. Số liệu theo bản mẫu đã duyệt (PHEP_GIO, PHEP_SET). Thân lốc là khối bụi thể tích, vật liệu M_PhepLoc (pipeline/ue_phep/loc.hlsl).
#include "DVKPhep.h"
#include "DVKAnimInstance.h"
#include "DVKKnight.h"
#include "DaoVongKiem.h"
#include "Animation/AnimSequence.h"
#include "Camera/CameraComponent.h"
#include "Components/AudioComponent.h"
#include "Components/PointLightComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/World.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/SpringArmComponent.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Sound/SoundBase.h"

namespace
{
	// Thời gian tính trên clip gốc, giây. Windup phát nhanh hơn bản mẫu để dễ dùng khi đánh nhau.
	constexpr float LonFire[2] = { 1.5f, 1.2f }, LonSpeed[2] = { 1.6f, 1.35f }, LonFree[2] = { 0.55f, 0.85f }, LonCool[2] = { 6.f, 3.f };
	constexpr float LocFire = 2.1f, LocLead = 0.6f, LocHold = 3.f, LocTall = 11.7f, LocBase = 1.35f, LocMouth = 3.9f, LocFar = 10.5f, LocSpin = 3.4f; // mét, giây
	constexpr float LocStay = LocFire + 0.95f + LocHold, LocEnd = LocStay + 1.45f;
	constexpr float BigRange = 3500.f, BigHold = 0.75f, BigBlast = 275.f, BigDamage = 70.f;
	const FLinearColor TiaNong(0.80f, 0.66f, 1.f), TiaLanh(0.52f, 0.30f, 1.f), CatSam(0.62f, 0.45f, 0.28f), CatNhat(0.88f, 0.76f, 0.58f);
	float SsLon(float A, float B, float X) { return FMath::SmoothStep(A, B, X); }

	struct FLocDang { float H, K, Al, Tan, R0, Rt, Dist, Side; };
	/** Hình dáng lốc theo tuổi, y hệt hàm than() của bản mẫu. Mét. */
	FLocDang LocDang(float T, float Far, float Ext, bool bStill)
	{
		FLocDang O;
		const float A = SsLon(0.75f, 1.45f, T), B = FMath::Clamp((T - LocFire) / 0.95f, 0.f, 1.f), Fly = 1.f - FMath::Pow(1.f - FMath::Clamp((T - LocFire + 0.02f) / 0.55f, 0.f, 1.f), 3.f);
		const float No = B <= 0.f ? 0.f : 1.f - FMath::Pow(1.f - B, 3.f) * FMath::Cos(B * 4.2f), Tr = FMath::Max(0.f, T - LocFire - 0.55f);
		O.Tan = SsLon(LocStay + Ext, LocEnd + Ext, T);
		O.H = FMath::Max(0.05f, LocTall * (0.17f * A * (1.f - No) + No));
		O.K = FMath::Clamp(O.H / LocTall, 0.f, 1.f);
		O.Al = A * (1.f - O.Tan);
		O.R0 = LocBase * (0.45f + 0.55f * O.K);
		O.Rt = 0.35f + (LocMouth - 0.35f) * FMath::Pow(O.K, 1.15f);
		O.Dist = bStill ? Far : 2.9f + (Far - 2.9f) * Fly + Tr * 0.35f * (Far > 6.f ? 1.f : 0.f);
		O.Side = bStill ? 0.f : 0.35f * FMath::Sin(Tr * 0.9f) * FMath::Min(1.f, Tr);
		return O;
	}
	/** Bán kính và độ lệch tâm của thân lốc ở độ cao Z (mét). */
	float LocBk(const FLocDang& O, float Z) { const float K = FMath::Clamp(Z / O.H, 0.f, 1.1f); return O.R0 * (1.f + 0.35f * FMath::Exp(-14.f * K)) + (O.Rt - O.R0) * FMath::Pow(K, 1.55f); }
	FVector LocTam(const FLocDang& O, float T, float Z) { const float K = FMath::Clamp(Z / O.H, 0.f, 1.f), L = SsLon(0.f, 0.25f, K) * K * O.H * 0.075f; return FVector(L * FMath::Sin(T * 1.15f + K * 3.1f), L * FMath::Cos(T * 0.95f + K * 2.6f), Z); }
}

void UDVKPhep::Spell(int32 Which)
{
	const UCharacterMovementComponent* M = K ? K->GetCharacterMovement() : nullptr;
	if (Big >= 0 && bFired && Which != Big && Cd[Which] <= 0.f) { Queue = Which; return; } // đang thu tay chiêu trước: nhớ lại, nối ngay khi được
	if (!M || Big >= 0 || Cd[Which] > 0.f || BigClips.Num() < 2 || !BigClips[Which] || K->IsSlashing() || M->IsFalling() || (Which == Loc && LocT >= 0.f && LocT < LocFire)) { return; }
	Big = Which; BigT = BigW = 0.f; bFired = bLeave = false;
	if (AController* C = K->GetController()) { C->SetIgnoreMoveInput(true); bRooted = true; }
	if (Which == Loc) { LocT = LocLead; LocFarM = LocFar; LocZ = K->GetActorLocation().Z - K->GetSimpleCollisionHalfHeight(); LocHit = 0.f; LocE = LocExt = 0.f; bLocStill = false; if (LocSound) { LocSound->FadeOut(0.3f, 0.f); LocSound = nullptr; } }
	USoundBase* S = Which == Loc ? SBig[0] : SBig[1];
	BigSound = S ? UGameplayStatics::SpawnSoundAtLocation(this, S, K->GetActorLocation(), FRotator::ZeroRotator, Which == Loc ? 1.f : 0.8f) : nullptr;
	if (Which == Loc) { LocSound = BigSound; }
}

void UDVKPhep::Unroot()
{
	if (bRooted) { if (AController* C = K->GetController()) { C->SetIgnoreMoveInput(false); } }
	bRooted = false;
}

/** Trả về true khi chiêu lớn đang giữ thân người. */
bool UDVKPhep::BodyBig(float Dt)
{
	for (float& C : Cd) { C = FMath::Max(0.f, C - Dt); }
	if (Big < 0) { return false; }
	UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(K->GetMesh()->GetAnimInstance());
	const bool bBusy = K->IsSlashing();
	if (!AI) { return false; }
	if (Cur >= 0) // đang bắn thường: rút tay nhanh rồi mới vào thế
	{
		Weight -= Dt / 0.07f;
		AI->UpperWeight = SsLon(0.f, 1.f, FMath::Max(0.f, Weight));
		if (Weight > 0.f) { return true; }
		Cur = -1;
	}
	const float Len = BigClips[Big]->GetPlayLength();
	BigT = FMath::Min(BigT + Dt * (bFired ? 1.f : LonSpeed[Big]), Len);
	if (!bFired && !bBusy && BigT >= LonFire[Big]) { bFired = true; Cd[Big] = LonCool[Big]; ++BigShots[Big]; Release(Big); }
	if (bFired && BigT > LonFire[Big] + LonFree[Big])
	{
		Unroot(); // từ đây đi hoặc bắn tiếp là cắt phần thu tay
		bLeave = bLeave || K->GetVelocity().Size2D() > 30.f || bWant[Gio] || bWant[Set] || Queue >= 0;
	}
	bLeave = bLeave || bBusy || BigT > Len - 0.2f;
	if (bLeave && !bFired) // bị ngắt khi đang tụ
	{
		if (Big == Loc) { LocT = -1.f; }
		if (BigSound) { BigSound->FadeOut(0.15f, 0.f); }
	}
	if (bLeave) { Unroot(); }
	BigW = FMath::Clamp(BigW + (bLeave ? -Dt / (bBusy ? 0.08f : 0.24f) : Dt / 0.16f), 0.f, 1.f);
	AI->bUpperDriven = true;
	AI->Upper = BigClips[Big];
	AI->UpperTime = BigT;
	AI->UpperWeight = SsLon(0.f, 1.f, BigW);
	AI->UpperFull = bLeave ? FMath::FInterpConstantTo(AI->UpperFull, 0.f, Dt, 7.f) : 1.f;
	AI->bReverse = false;
	const FRotator Aim = K->GetControlRotation();
	K->GetCharacterMovement()->bOrientRotationToMovement = bLeave;
	if (!bLeave && (!bFired || Big == SetLon)) { K->SetActorRotation(FMath::RInterpTo(K->GetActorRotation(), FRotator(0.f, Aim.Yaw, 0.f), Dt, bFired ? 5.f : 14.f)); }
	AI->UpperYaw = FMath::FInterpTo(AI->UpperYaw, 0.f, Dt, 12.f);
	AI->UpperPitch = FMath::FInterpTo(AI->UpperPitch, Big == SetLon && !bLeave ? FMath::Clamp(FRotator::NormalizeAxis(Aim.Pitch) + 4.f, -25.f, 30.f) * SsLon(0.5f, LonFire[1], BigT) : 0.f, Dt, 14.f);
	if (bLeave && BigW <= 0.f) { Big = -1; AI->Upper = nullptr; AI->UpperWeight = 0.f; Since = 9.f; if (Queue >= 0) { const int32 Q = Queue; Queue = -1; if (!bBusy) { Spell(Q); } } }
	return Big >= 0;
}

void UDVKPhep::Release(int32 Which)
{
	const FVector Fwd = FRotator(0.f, K->GetControlRotation().Yaw, 0.f).Vector();
	if (Which == Loc)
	{
		LocDir = Fwd; LocAt = K->GetActorLocation();
		FHitResult H; FCollisionQueryParams Q(NAME_None, false, K);
		const FVector A = LocAt + FVector(0, 0, 60.f); // vật cản tĩnh (tường, cây to) chặn đường lốc; bù nhìn thì cuốn đi
		if (GetWorld()->SweepSingleByObjectType(H, A, A + Fwd * LocFar * 100.f, FQuat::Identity, FCollisionObjectQueryParams(ECC_WorldStatic), FCollisionShape::MakeSphere(50.f), Q) && H.ImpactNormal.Z < 0.6f) { LocFarM = FMath::Clamp(H.Distance / 100.f - 0.6f, 2.9f, LocFar); }
		Shake = 1.f; ShakeAt = 0.5f;
		return;
	}
	FVector Aim;
	if (!AimAt(Aim)) { return; }
	const FVector P = HandAt(TEXT("hand_r")), D = (Aim - P).GetSafeNormal();
	FHitResult H; FCollisionQueryParams Q(NAME_None, false, K);
	bool bHit = GetWorld()->SweepSingleByChannel(H, P, P + D * BigRange, FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(13.f), Q);
	if (!bHit) { const FVector E = P + D * BigRange; bHit = GetWorld()->LineTraceSingleByChannel(H, E, E - FVector(0, 0, 3000.f), ECC_Visibility, Q); if (!bHit) { H.ImpactPoint = E; H.ImpactNormal = -D; } } // hụt: tia rơi xuống đất ở hết tầm
	Beam.End = H.ImpactPoint; Beam.Normal = H.ImpactNormal; Beam.Age = 0.f; Beam.Seed = Rnd.RandHelper(100000); Beam.bHit = bHit;
	const bool bVaoLoc = ComboBig(P, D) && LocT > LocFire && !bLocStill;
	if (BigSound) { BigSound->FadeOut(0.05f, 0.f); }
	if (USoundBase* S = SBig[2 + Rnd.RandHelper(2)]) { UGameplayStatics::PlaySoundAtLocation(this, S, P, 1.f); UGameplayStatics::PlaySoundAtLocation(this, S, Beam.End, 0.6f, 0.9f); }
	Shake = 1.f; ShakeAt = 1.f;
	for (ADVKBuNhin* B : Dummies)
	{
		const float R = B ? FVector::Dist(B->GetActorLocation() + FVector(0, 0, 90.f), Beam.End) : 1e9f;
		if (R > BigBlast + 60.f || B->IsDown()) { continue; }
		++BigHits[SetLon];
		B->Shock = 4.f;
		B->Hit(BigDamage * (1.f - 0.6f * FMath::Clamp((R - 80.f) / BigBlast, 0.f, 1.f)), (B->GetActorLocation() - Beam.End + D * 60.f).GetSafeNormal2D(), 9.f);
	}
	if (!bHit || bVaoLoc) { return; }
	const FVector N = Beam.Normal;
	for (int32 I = 0; I < 55; ++I)
	{
		const FVector V = (N * 0.9f + Rnd.VRand()).GetSafeNormal() * Rnd.FRandRange(150.f, 1500.f);
		Puff(Beam.End + N * 15.f, V, Rnd.FRandRange(18.f, 36.f), Rnd.FRandRange(60.f, 135.f), Rnd.FRandRange(0.6f, 1.7f), Rnd.FRandRange(0.25f, 0.5f), FMath::Lerp(FLinearColor(0.10f, 0.09f, 0.085f), FLinearColor(0.30f, 0.26f, 0.23f), Rnd.FRand()), 4.5f);
	}
	for (int32 I = 0; I < 60; ++I) { FSpark& S = Sparks.AddDefaulted_GetRef(); S.P = Beam.End + N * 5.f; S.V = (N * 1.2f + Rnd.VRand()).GetSafeNormal() * Rnd.FRandRange(250.f, 1500.f); S.Life = Rnd.FRandRange(0.25f, 1.1f); S.W = Rnd.FRandRange(0.25f, 0.7f); }
	for (int32 I = 0; I < 34; ++I) { FChunk& C = Chunks.AddDefaulted_GetRef(); C.P = Beam.End + N * 8.f; C.V = (N * 1.3f + Rnd.VRand()).GetSafeNormal() * Rnd.FRandRange(250.f, 950.f); C.S = 1.8f + 7.f * FMath::Pow(Rnd.FRand(), 3.f); C.Ax = Rnd.VRand(); C.W = Rnd.FRandRange(4.f, 16.f); C.Floor = Beam.End.Z; }
}

/** Cục đá nhỏ tám mặt, vẽ cả hai chiều. */
void UDVKPhep::Rock(FBuf& B, const FVector& P, float S, const FQuat& Q, int32 Seed)
{
	FRandomStream R(Seed);
	FVector V[6] = { { 1, 0, 0 }, { 0, 1, 0 }, { -1, 0, 0 }, { 0, -1, 0 }, { 0, 0, 1 }, { 0, 0, -1 } };
	for (FVector& A : V) { A = P + Q.RotateVector(A * R.FRandRange(0.6f, 1.2f) + R.VRand() * 0.25f) * S; }
	for (int32 I = 0; I < 8; ++I)
	{
		const FVector A = V[I % 4], C = V[(I + 1) % 4], D = V[I < 4 ? 4 : 5];
		FVector N = FVector::CrossProduct(C - A, D - A).GetSafeNormal();
		if (FVector::DotProduct(N, A + C + D - P * 3.f) < 0.f) { N = -N; }
		const int32 J = B.V.Num();
		B.V.Append({ A, C, D });
		for (int32 U = 0; U < 3; ++U) { B.N.Add(N); B.C.Add(FLinearColor::White); B.UV.Add(FVector2D::ZeroVector); }
		B.T.Append({ J, J + 1, J + 2, J, J + 2, J + 1 });
	}
}

void UDVKPhep::TickLoc(FBuf& B, float Dt)
{
	const bool bOn = LocT >= 0.f && LocT < LocEnd + LocExt + 0.6f;
	if (LocMesh) { LocMesh->SetVisibility(bOn && LocT < LocEnd + LocExt); }
	if (!bOn) { LocT = -1.f; LocE = 0.f; return; }
	const float Stay = LocStay + LocExt, End = LocEnd + LocExt;
	if (Big == Loc && !bFired) { LocT = LocLead + BigT; LocDir = K->GetActorForwardVector(); LocAt = K->GetActorLocation(); }
	else { LocT += Dt; }
	const float Tu = LocT;
	const FLocDang O = LocDang(Tu, LocFarM, LocExt, bLocStill);
	FVector C = LocAt + LocDir * O.Dist * 100.f + FVector::CrossProduct(FVector::UpVector, LocDir) * O.Side * 100.f;
	FHitResult H; FCollisionQueryParams Q(NAME_None, false, K);
	if (GetWorld()->LineTraceSingleByObjectType(H, FVector(C.X, C.Y, LocZ + 220.f), FVector(C.X, C.Y, LocZ - 900.f), FCollisionObjectQueryParams(ECC_WorldStatic), Q)) { LocZ = FMath::FInterpTo(LocZ, H.ImpactPoint.Z, Dt, 9.f); }
	C.Z = LocZ;
	LocC = C;
	if (LocSound) { LocSound->SetWorldLocation(C + FVector(0, 0, 200.f)); }
	if (LocMesh && LocMat)
	{
		LocMesh->SetWorldLocation(C + FVector(0, 0, 620.f)); // hộp 13 x 13 x 13,6 m, từ -0,6 m tới 13 m
		const TPair<const TCHAR*, float> V[] = { { TEXT("Tg"), Tu }, { TEXT("Cao"), O.H }, { TEXT("Chan"), O.R0 }, { TEXT("Mieng"), O.Rt }, { TEXT("Tn"), O.Tan }, { TEXT("Al"), FMath::Min(1.f, O.Al * 1.3f) } };
		for (const auto& A : V) { LocMat->SetScalarParameterValue(A.Key, A.Value); }
	}
	// Đá, đất cuốn quanh thân lốc.
	const float Rise = FMath::Min(Tu, Stay);
	for (int32 I = 0; I < 150; ++I)
	{
		FRandomStream R(I * 77 + 5);
		const float Cu = 1.6f + R.FRand() * 2.2f, Ph = FMath::Frac(Rise / Cu + R.FRand()), U = R.FRand(), Out = R.FRand(), An0 = R.FRand() * 6.283f, Lag = 0.75f + 0.4f * R.FRand(), S = 1.2f + 7.f * FMath::Pow(R.FRand(), 4.f);
		if (O.K < 0.3f && U > 0.35f) { continue; }
		float Z = 0.05f + FMath::Pow(Ph, 1.2f) * O.H * (0.3f + 0.65f * U);
		const float Rr = LocBk(O, Z) * (1.02f + 0.55f * Out) + 0.1f, An = An0 + LocSpin * Tu * Lag / (1.f + Z * 0.03f), Fall = FMath::Max(0.f, Tu - Stay - 0.35f * Out);
		const FVector Ce = LocTam(O, Tu, Z);
		Z = FMath::Max(0.02f, Z - 4.4f * Fall * Fall);
		const float Fade = FMath::Clamp(FMath::Min(Ph, 1.f - Ph) * 10.f, 0.f, 1.f) * (Tu > Stay ? 1.f - SsLon(End - 0.2f, End + 0.6f, Tu) : O.Al);
		if (Fade < 0.05f) { continue; }
		Rock(B, C + FVector(Ce.X + FMath::Cos(An) * Rr, Ce.Y + FMath::Sin(An) * Rr, Z) * 100.f, S * Fade, FQuat(R.VRand(), Tu * R.FRandRange(3.f, 12.f)), I);
	}
	// Bụi tạt sát đất quanh chân lốc.
	if (O.Al > 0.2f)
	{
		for (LocPuff += Dt * 55.f * O.K; LocPuff > 1.f; LocPuff -= 1.f)
		{
			const float An = Rnd.FRand() * 6.283f, Rr = O.R0 * Rnd.FRandRange(1.5f, 2.9f) * 100.f;
			const FVector Dir(FMath::Cos(An), FMath::Sin(An), 0.f), Tg(-Dir.Y, Dir.X, 0.f);
			Puff(C + Dir * Rr + FVector(0, 0, 18.f), Tg * Rnd.FRandRange(320.f, 620.f) - Dir * 90.f + FVector(0, 0, 40.f), Rnd.FRandRange(18.f, 30.f), Rnd.FRandRange(50.f, 100.f), Rnd.FRandRange(0.6f, 1.2f), 0.30f, FMath::Lerp(CatSam, CatNhat, Rnd.FRand()), 1.8f);
		}
	}
	// Cuốn và gây sát thương từ lúc phóng tới lúc tan.
	if (Tu < LocFire || Tu > Stay) { if (Tu > Stay && LocE > 0.f && LocSound) { LocSound->FadeOut(1.4f, 0.f); LocSound = nullptr; } return; }
	LocHit -= Dt;
	const bool bPulse = LocHit <= 0.f;
	if (bPulse) { LocHit = 0.4f; }
	for (ADVKBuNhin* D : Dummies)
	{
		if (!D || !D->CanCatch()) { continue; }
		const float Near = FVector::Dist2D(D->GetActorLocation(), C) - O.R0 * 100.f;
		if (Near > (LocE > 0.f ? 260.f : 170.f) && !D->IsCaught()) { continue; }
		if (D->Charge > 0.f) { Electrify(); } // mục tiêu đang tích điện bị cuốn vào: lốc nhiễm điện
		D->Wind = 4.f;
		if (LocE > 0.f) { D->Charge = 5.f; }
		D->Catch(C, LocBk(O, 3.f) * 100.f + 95.f);
		if (bPulse) { ++BigHits[Loc]; D->Hit(LocE > 0.f ? 16.f : 9.f, D->GetActorLocation() - C, 0.f); }
	}
}

/** Thân sét to: lõi trắng dày mỏng không đều, góc gấp nối liền; quầng tím vẽ theo đường đã làm mượt để không chồng thành đốm. */
void UDVKPhep::Trunk(FBuf& B, const TArray<FVector>& Pts, const FVector& Eye, float W, const FLinearColor& C, float Quang, bool bNhon)
{
	const int32 N = Pts.Num();
	if (N < 2 || W < 0.05f) { return; }
	auto Dai = [&](const TArray<FVector>& P, float Half, float Core, const FLinearColor& Col)
	{
		const int32 I0 = B.V.Num();
		for (int32 I = 0; I < N; ++I)
		{
			const FVector To = (Eye - P[I]).GetSafeNormal(), Da = (P[I] - P[FMath::Max(I - 1, 0)]).GetSafeNormal(), Db = (P[FMath::Min(I + 1, N - 1)] - P[I]).GetSafeNormal();
			const FVector Na = FVector::CrossProduct(I ? Da : Db, To).GetSafeNormal(), S = (Na + FVector::CrossProduct(I < N - 1 ? Db : Da, To).GetSafeNormal()).GetSafeNormal();
			const float Goc = Core > 0.f ? 1.f / FMath::Max(0.6f, (float)FVector::DotProduct(S, Na)) : 1.f, Vary = Core > 0.f ? 0.82f + 0.26f * FMath::Sin(I * 1.9f) * FMath::Sin(I * 0.7f + 1.f) : 1.f, Tip = bNhon ? FMath::Lerp(0.15f, 1.f, FMath::Min(1.f, FMath::Min(I, N - 1 - I) / (0.3f * N))) : FMath::Lerp(0.55f, 1.f, FMath::Min(1.f, I / 3.f)); // gọn lại ở lòng bàn tay
			const FVector O = S * FMath::Max(Half * Goc * Vary * Tip, (float)FVector::Dist(Eye, P[I]) * (bNhon ? 0.0012f : 0.0022f));
			FLinearColor K2 = Col; K2.A = Core;
			B.V.Append({ P[I] - O, P[I] + O }); B.UV.Append({ FVector2D(I, 0.f), FVector2D(I, 1.f) }); B.N.Append({ To, To }); B.C.Append({ K2, K2 });
			if (I) { const int32 J = I0 + I * 2; B.T.Append({ J - 2, J - 1, J + 1, J - 2, J + 1, J }); }
		}
	};
	TArray<FVector> Em = Pts;
	for (int32 L = 0; L < 12; ++L) { const TArray<FVector> Q = Em; for (int32 I = 1; I < N - 1; ++I) { Em[I] = (Q[I - 1] + Q[I] * 2.f + Q[I + 1]) * 0.25f; } }
	Dai(Em, W * 6.5f, 0.f, FLinearColor(0.42f, 0.20f, 1.f) * (C.B * Quang));
	Dai(Pts, W * 1.35f, 1.f, C);
}

/** Vài tia dài ngắn ngẫu nhiên uốn quanh một thân. Ring(góc, độ cao cm) cho điểm trên vòng bao. */
void UDVKPhep::AuraAt(FBuf& Tia, const FVector& Eye, TFunctionRef<FVector(float, float)> Ring, int32 So, float Muc, int32 Hat) const
{
	for (int32 I = 0; I < So; ++I)
	{
		const float Doi = 0.42f + 0.09f * I, Gio0 = Clock / Doi + I * 0.37f + Hat * 0.61f, U = FMath::Frac(Gio0);
		const int32 Luot = Hat * 7919 + I * 131 + FMath::FloorToInt(Gio0) * 17;
		FRandomStream R(Luot), Rj(Luot + (int32)(Clock * 12.f) * 7);
		const float An0 = R.FRand() * 6.283f, Vong = (R.FRand() < 0.35f ? R.FRandRange(7.f, 11.f) : R.FRandRange(2.4f, 6.f)) * (R.FRand() < 0.5f ? -1.f : 1.f), Z0 = 12.f + ((I * 2 + FMath::FloorToInt(Gio0)) % 5) * 30.f + R.FRandRange(-10.f, 14.f), Z1 = FMath::Clamp(Z0 + R.FRandRange(-35.f, 105.f), 8.f, 182.f), Song = R.FRandRange(6.f, 16.f), Pha = R.FRand() * 6.283f;
		const float Dau = SsLon(0.f, 0.32f, U), Duoi = SsLon(0.62f, 1.f, U);
		const int32 N = FMath::Clamp(FMath::CeilToInt(FMath::Abs(Vong) * (Dau - Duoi) / 0.42f), 0, 28);
		if (N < 2) { continue; }
		TArray<FVector> P;
		for (int32 J = 0; J <= N; ++J)
		{
			const float S = FMath::Lerp(Duoi, Dau, J / (float)N);
			P.Add(Ring(An0 + Vong * S + Clock * 0.8f, FMath::Max(5.f, FMath::Lerp(Z0, Z1, S) + Song * FMath::Sin(S * 9.f + Pha))));
		}
		Trunk(Tia, Jag(P, Rj, 0.17f, 3), Eye, R.FRandRange(0.5f, 1.05f) * (0.6f + 0.4f * Muc), FLinearColor(0.85f, 0.72f, 1.f) * (0.45f + 0.45f * Muc), 0.45f, true);
	}
}

/** Điện dính người: tia ngắn dài ngẫu nhiên lóe rồi tắt trên mặt thân, đầu, tay; thỉnh thoảng bật ra ngoài. Không tia nào đi hết vòng thân. */
void UDVKPhep::Crackle(FBuf& Tia, const FVector& Eye, const FTransform& Tr, int32 So, float Muc, int32 Hat) const
{
	const FVector E = Tr.InverseTransformPosition(Eye);
	const float Truoc = FMath::Atan2(E.Y, E.X);
	for (int32 I = 0; I < So; ++I)
	{
		const float G = Clock / (0.13f + 0.035f * (I % 4)) + I * 0.43f + Hat * 0.29f, U = FMath::Frac(G);
		FRandomStream R(Hat * 7919 + I * 131 + FMath::FloorToInt(G) * 977);
		if (R.FRand() < 0.35f) { continue; } // nghỉ: chỗ có chỗ không
		const int32 N = R.RandRange(3, 7);
		TArray<FVector> P;
		if (R.FRand() < 0.3f) // dọc cánh tay
		{
			const float Ben = R.FRand() < 0.5f ? -1.f : 1.f, X0 = R.FRandRange(18.f, 45.f), X1 = R.FRandRange(60.f, 92.f), Phia = E.Y > 0.f ? 1.f : -1.f;
			for (int32 J = 0; J <= N; ++J) { P.Add(FVector(Ben * FMath::Lerp(X0, X1, J / (float)N), Phia * R.FRandRange(4.f, 13.f), 132.f + R.FRandRange(-11.f, 13.f))); }
		}
		else // đi lang thang trên thân, đầu; tổng góc quay dưới một phần tư vòng
		{
			float Z = R.FRandRange(45.f, 180.f), An = Truoc + R.FRandRange(-1.4f, 1.4f);
			const float Dz = R.FRandRange(8.f, 21.f) * (Z > 115.f ? -1.f : 1.f), Da = R.FRandRange(-1.3f, 1.3f) / N;
			for (int32 J = 0; J <= N; ++J)
			{
				const float Rr = Z < 68.f ? 17.f : Z < 143.f ? 27.f : 20.f;
				P.Add(FVector(FMath::Cos(An) * Rr, FMath::Sin(An) * Rr * 0.85f, Z));
				Z = FMath::Clamp(Z + Dz * R.FRandRange(0.4f, 1.6f), 20.f, 192.f); An += Da * R.FRandRange(0.f, 2.f);
			}
		}
		if (R.FRand() < 0.3f) { const FVector Ra(P.Last().X, P.Last().Y, 0.f); P.Add(P.Last() + Ra.GetSafeNormal() * R.FRandRange(12.f, 32.f) + R.VRand() * 10.f); }
		for (FVector& Q : P) { Q = Tr.TransformPosition(Q); }
		FRandomStream Rj(I * 53 + (int32)(Clock * 24.f) * 7);
		const float Tat = 1.f - SsLon(0.55f, 1.f, U);
		Trunk(Tia, Jag(P, Rj, 0.2f, 2), Eye, R.FRandRange(0.7f, 1.5f) * (0.4f + 0.6f * Tat), FLinearColor(0.85f, 0.72f, 1.f) * (Muc * Tat), 0.45f, true);
	}
}

void UDVKPhep::Electrify()
{
	if (LocT < 0.f || LocE > 0.f) { return; }
	LocE = 0.01f; LocExt = 2.2f; ++Combo[1];
	if (LocSound) { LocSound->FadeOut(0.5f, 0.f); }
	LocSound = SBig[4] ? UGameplayStatics::SpawnSoundAtLocation(this, SBig[4], LocC, FRotator::ZeroRotator, 1.f) : nullptr;
	Shake = 1.f; ShakeAt = 0.7f;
}

/** Tia sét to chạm gió: xuyên vào lốc đang xoáy thì lốc nhiễm điện, trúng mục tiêu đang dính gió thì lốc sét mọc tại chỗ. */
bool UDVKPhep::ComboBig(const FVector& P, const FVector& D)
{
	const bool bLoc = LocT > LocFire && LocT < LocStay + LocExt;
	if (bLoc)
	{
		const FVector2D A(P), F(D), C(LocC);
		const float U = FVector2D::DotProduct(C - A, F) / FMath::Max(0.01f, (float)F.SizeSquared()), Den = FVector::Dist(P, Beam.End) + 150.f;
		const FVector Q = P + D * U;
		const FLocDang O = LocDang(LocT, LocFarM, LocExt, bLocStill);
		const float Z = (Q.Z - LocC.Z) / 100.f, R = LocBk(O, FMath::Max(0.f, Z)) * 100.f;
		if (U > 0.f && U < Den && Z > -1.f && Z < O.H && FVector2D::Distance(FVector2D(Q), C) < R + 60.f) { Beam.End = P + D * FMath::Max(80.f, U - R * 0.8f); Beam.Normal = -D; Beam.bHit = true; Electrify(); return true; }
	}
	ADVKBuNhin* Near = nullptr;
	float Best = 170.f;
	for (ADVKBuNhin* B : Dummies)
	{
		const float R = B && B->Wind > 0.f && (!B->IsDown() || B->IsCaught()) ? FVector::Dist(B->Middle(), Beam.End) : 1e9f;
		if (R < Best) { Best = R; Near = B; }
	}
	if (!Near) { return false; }
	if (bLoc && Near->IsCaught()) { Electrify(); return true; }
	if (Big == Loc) { return false; }
	bLocStill = true; LocE = LocExt = 0.f; LocT = LocFire; LocFarM = LocFar;
	LocDir = D.GetSafeNormal2D(); LocC = Near->GetActorLocation(); LocAt = LocC - LocDir * LocFar * 100.f; LocZ = LocC.Z; LocHit = 0.f;
	if (LocSound) { LocSound->FadeOut(0.3f, 0.f); }
	Electrify();
	return true;
}

/** Điện quanh thân lốc: vài sợi dài uốn theo thân, tia đánh xuống đất, tia bắt vào mục tiêu đang bị cuốn, chớp trong ruột. */
void UDVKPhep::DrawLocSet(FBuf& B, FBuf& Tia, const FVector& Eye, float Dt)
{
	const bool bOn = LocT > 0.f && LocT < LocEnd + LocExt && LocE > 0.f;
	float L = 0.f;
	if (bOn)
	{
		LocE = FMath::Min(1.f, LocE + Dt / 0.45f);
		const FLocDang O = LocDang(LocT, LocFarM, LocExt, bLocStill);
		const float E = LocE * O.Al;
		for (int32 I = 0; I < 9 && E > 0.05f; ++I)
		{
			const float Doi = 0.34f + 0.05f * I, G = Clock / Doi + I * 0.31f, U = FMath::Frac(G);
			const int32 Luot = I * 211 + FMath::FloorToInt(G) * 19;
			FRandomStream R(Luot), Rj(Luot + (int32)(Clock * 14.f) * 5);
			const float Tren = O.H * 0.92f * FMath::Min(1.f, 0.3f + LocE), Z0 = FMath::Lerp(0.3f, Tren, ((I * 4) % 9 + R.FRand()) / 9.f), Z1 = FMath::Clamp(Z0 + R.FRandRange(-1.2f, 3.2f), 0.2f, Tren), An0 = R.FRand() * 6.283f, Vong = R.FRand() < 0.3f ? R.FRandRange(4.5f, 7.f) : R.FRandRange(1.4f, 3.6f), Ra = R.FRandRange(1.12f, 1.28f), Dau = SsLon(0.f, 0.3f, U), Duoi = SsLon(0.62f, 1.f, U);
			const int32 N = FMath::Clamp(FMath::CeilToInt(Vong * (Dau - Duoi) / 0.3f), 0, 24);
			if (N < 2) { continue; }
			TArray<FVector> P;
			for (int32 J = 0; J <= N; ++J)
			{
				const float S = FMath::Lerp(Duoi, Dau, J / (float)N), Z = FMath::Lerp(Z0, Z1, S), An = An0 + Vong * S + Clock * LocSpin, Rr = LocBk(O, Z) * Ra + 0.12f;
				P.Add(LocC + (LocTam(O, LocT, Z) + FVector(FMath::Cos(An) * Rr, FMath::Sin(An) * Rr, 0.f)) * 100.f);
			}
			Trunk(Tia, Jag(P, Rj, 0.15f, 3), Eye, R.FRandRange(1.6f, 3.6f) * (0.5f + 0.5f * E), FLinearColor(0.86f, 0.74f, 1.f) * (0.4f + 0.6f * E), 0.6f, true);
		}
		for (int32 I = 0; I < 3; ++I) // đánh xuống đất
		{
			FRandomStream R(I * 53 + (int32)((Clock * 30.f + I * 2.f) / 5.f) * 71);
			if (R.FRand() > 0.6f * E) { continue; }
			const float Z = R.FRandRange(1.6f, 4.5f), An = R.FRand() * 6.283f, Xa = O.R0 + R.FRandRange(1.4f, 3.2f);
			const FVector H(FMath::Cos(An), FMath::Sin(An), 0.f), A = LocC + (LocTam(O, LocT, Z) + H * LocBk(O, Z) * 1.1f) * 100.f, G = LocC + H * Xa * 100.f + FVector(0, 0, 3.f);
			Trunk(Tia, Jag({ A, (A + G) * 0.5f + H * 35.f + FVector(0, 0, 30.f), G }, R, 0.13f, 4), Eye, 2.2f, FLinearColor(0.86f, 0.74f, 1.f) * 0.9f, 0.5f, true);
		}
		for (const ADVKBuNhin* D : Dummies)
		{
			if (!D || !D->IsCaught() || E < 0.2f) { continue; }
			FRandomStream R((int32)(Clock * 15.f) * 91 + D->GetUniqueID());
			const FVector M = D->Middle(), Ra = (M - LocC).GetSafeNormal2D();
			const float Z = FMath::Clamp((float)(M.Z - LocC.Z) / 100.f + 1.2f, 1.f, O.H * 0.9f);
			const FVector A = LocC + (LocTam(O, LocT, Z) + Ra * LocBk(O, Z)) * 100.f;
			Trunk(Tia, Jag({ A, (A + M) * 0.5f + R.VRand() * 25.f, M }, R, 0.13f, 4), Eye, 2.4f, FLinearColor(0.86f, 0.74f, 1.f), 0.5f, true);
		}
		// Chớp trong ruột lốc: hai điểm sáng nhảy chỗ, chiếu xuyên qua bụi.
		for (int32 I = 0; I < 2; ++I)
		{
			FRandomStream R(I * 17 + (int32)((Clock * 30.f + I * 3.f) / 5.f) * 37);
			const float Z = R.FRandRange(0.8f, O.H * 0.85f), Mu = E * FMath::Pow(R.FRand(), 1.7f);
			const FVector C = LocTam(O, LocT, Z) + FVector(R.FRandRange(-0.4f, 0.4f), R.FRandRange(-0.4f, 0.4f), 0.f) * LocBk(O, Z);
			if (LocMat) { LocMat->SetVectorParameterValue(I ? TEXT("ChopB") : TEXT("ChopA"), FLinearColor(C.X, C.Y, C.Z, 1.f)); LocMat->SetScalarParameterValue(I ? TEXT("SangB") : TEXT("SangA"), Mu); }
			if (!I) { Lights[2]->SetWorldLocation(LocC + FVector(C.X, C.Y, FMath::Max(2.2f, (float)C.Z * 0.6f)) * 100.f + (Eye - LocC).GetSafeNormal2D() * (O.R0 + 1.2f) * 100.f); }
			L = FMath::Max(L, 70.f * E * (0.35f + Mu));
		}
	}
	if (LocMat) { LocMat->SetScalarParameterValue(TEXT("Dien"), bOn ? LocE : 0.f); if (!bOn) { LocMat->SetScalarParameterValue(TEXT("SangA"), 0.f); LocMat->SetScalarParameterValue(TEXT("SangB"), 0.f); } }
	Lights[2]->SetAttenuationRadius(1500.f);
	Lights[2]->SetIntensity(L);
	// Mục tiêu dính gió: bụi mỏng cuộn quanh. Dính sét hoặc tích điện: tia lóe ngẫu nhiên trên người, chớp nhẹ.
	for (int32 I = 0; I < Dummies.Num(); ++I)
	{
		ADVKBuNhin* D = Dummies[I];
		UPointLightComponent* Den = Lights[3 + I];
		float Sang = 0.f;
		if (D && (D->Shock > 0.f || D->Charge > 0.f))
		{
			const bool bNang = D->Charge > 0.f; // tích điện (gió + sét) dày và sáng hơn dính sét thường
			const float Mu = FMath::Clamp(FMath::Max(D->Shock, D->Charge) / 0.6f, 0.f, 1.f);
			Crackle(Tia, Eye, D->Body(), bNang ? 8 : 4, Mu, I);
			const float Nhip = Clock * 6.f + I * 0.37f;
			FRandomStream R(FMath::FloorToInt(Nhip) * 41 + I * 7);
			Den->SetWorldLocation(D->Middle() + (Eye - D->Middle()).GetSafeNormal() * 95.f);
			Sang = R.FRand() < (bNang ? 0.65f : 0.5f) ? Mu * R.FRandRange(2.f, bNang ? 5.f : 3.6f) * FMath::Exp(-FMath::Frac(Nhip) * 4.f) : 0.f; // chớp nhẹ: lóe rồi tắt ngay
		}
		else if (D && D->Wind > 0.f && !D->IsCaught() && !D->IsDown() && Rnd.FRand() < Dt * 26.f)
		{
			const float An = Rnd.FRand() * 6.283f;
			const FVector H(FMath::Cos(An), FMath::Sin(An), 0.f);
			Puff(D->GetActorLocation() + H * 48.f + FVector(0, 0, Rnd.FRandRange(15.f, 150.f)), FVector(-H.Y, H.X, 0.25f) * 210.f - H * 30.f, 6.f, Rnd.FRandRange(14.f, 24.f), Rnd.FRandRange(0.4f, 0.7f), 0.3f, FMath::Lerp(CatSam, CatNhat, Rnd.FRand()), 1.2f, FVector(-H.Y, H.X, 0.f), 1.8f);
		}
		Den->SetIntensity(Sang);
	}
}

void UDVKPhep::DrawBig(FBuf& B, FBuf& Tia, const FVector& Eye, float Dt)
{
	float L0 = 0.f, L1 = 0.f;
	const FVector Hip = K->GetMesh()->GetSocketLocation(TEXT("pelvis")), Fwd = K->GetActorForwardVector(), Rt = K->GetActorRightVector();
	const FVector Foot(Hip.X, Hip.Y, K->GetActorLocation().Z - K->GetSimpleCollisionHalfHeight());
	const float Be = Beam.Age, Ch = Big == SetLon && !bLeave && !bFired ? SsLon(0.f, 0.85f, BigT / LonFire[1]) : 0.f;
	const float Aura = Be >= 0.f ? (0.28f + 0.35f * FMath::Exp(-Be * 9.f)) * (1.f - SsLon(BigHold, BigHold + 0.4f, Be)) : Ch;
	if (Aura > 0.02f)
	{
		// Aura: ít tia, mỗi tia dài ngắn ngẫu nhiên, uốn quanh người từ thấp lên cao, luôn cách thân. Đầu tia bò tới, đuôi rút theo, hết lượt thì mọc tia khác chỗ khác.
		auto Ring = [&](float An, float Z) { const float R = Z < 110.f ? FMath::Lerp(82.f, 50.f, SsLon(0.f, 110.f, Z)) : FMath::Lerp(50.f, 44.f, SsLon(110.f, 180.f, Z)); return Foot + (Fwd * FMath::Cos(An) * 1.25f + Rt * FMath::Sin(An)) * R + FVector(0, 0, Z); };
		AuraAt(Tia, Eye, Ring, 2 + FMath::RoundToInt(3.f * Aura), Aura, 0);
		Lights[0]->SetWorldLocation(Foot + FVector(0, 0, 150.f) + Fwd * 95.f); L0 = 13.f * Aura * (0.7f + 0.3f * FMath::Sin(Clock * 61.f));
	}
	if (Be >= 0.f)
	{
		const float Kk = Be < BigHold ? 1.f - 0.3f * Be / BigHold : 0.7f * (1.f - SsLon(BigHold, BigHold + 0.22f, Be));
		if (Kk > 0.01f)
		{
			// Một thân sét to. Sét thật đánh lại vài nhịp theo đường mới, mỗi nhịp lóe rồi dịu; giữa hai nhịp thân đứng yên nên mắt kịp thấy rõ.
			const float Nhip[] = { 0.f, 0.13f, 0.27f, 0.43f, 0.60f };
			int32 Ni = 0;
			while (Ni < 4 && Be >= Nhip[Ni + 1]) { ++Ni; }
			const float Loe = 0.62f + 0.38f * FMath::Exp(-(Be - Nhip[Ni]) * 13.f);
			FRandomStream Rt0(Beam.Seed + Ni * 13), R(Beam.Seed + (int32)(Be * 20.f) * 31);
			const FVector P = HandAt(TEXT("hand_r")), D = Beam.End - P, F = D.GetSafeNormal();
			const float Len = D.Size(), Lech = FMath::Min(Len * 0.045f, 60.f);
			FVector X, Y; F.FindBestAxisVectors(X, Y);
			auto Off = [&](float U, float W) { const float A = Rt0.FRand() * 6.283f; return P + D * U + (X * FMath::Cos(A) + Y * FMath::Sin(A)) * W * Rt0.FRandRange(0.6f, 1.f); };
			TArray<FVector> Goc = { P };
			const int32 Doan = FMath::Clamp(FMath::RoundToInt(Len / 170.f), 3, 14); // khúc gấp lớn cách nhau ~1,7 m
			for (int32 J = 1; J < Doan; ++J) { Goc.Add(Off((J + Rt0.FRandRange(-0.3f, 0.3f)) / Doan, Lech)); }
			Goc.Add(Beam.End);
			TArray<FVector> Main = Jag(Goc, Rt0, 0.075f, 3);
			// Nhìn dọc theo tia thì chiều dài bị co lại: thu độ lệch ngang theo góc nhìn, không thì tia cuộn thành cục.
			const float GocNhin = FMath::Acos(FMath::Clamp((float)FVector::DotProduct((P - Eye).GetSafeNormal(), (Beam.End - Eye).GetSafeNormal()), -1.f, 1.f));
			for (FVector& V : Main) { const FVector Tr = P + F * FVector::DotProduct(V - P, F); V = Tr + (V - Tr) * FMath::Min(1.f, 0.13f * GocNhin * (float)FVector::Dist(Eye, Tr) / FMath::Max(1.f, Lech)); }
			const float Ro = FMath::Clamp(GocNhin / 0.5f, 0.3f, 1.f);
			Trunk(Tia, Main, Eye, 8.5f * Kk * Loe, FLinearColor(0.90f, 0.80f, 1.f) * (0.55f + 0.45f * Loe) * FMath::Min(1.f, Kk * 1.6f), Ro);
			const int32 Nm = Main.Num();
			for (int32 J = 0; J < 9; ++J) // tia nhỏ quấn sát quanh thân, hai đầu bám vào thân
			{
				const int32 I0 = R.RandRange(0, FMath::Max(0, Nm - 9)), Dai = FMath::Min(R.RandRange(5, 9), Nm - 1 - I0);
				const float A0 = R.FRand() * 6.283f, Go = R.FRandRange(2.f, 4.5f), Rd = R.FRandRange(16.f, 32.f) * FMath::Lerp(0.6f, 1.f, Ro);
				TArray<FVector> Pt;
				for (int32 U = 0; U <= Dai; ++U) { const float S = U / (float)Dai, An = A0 + Go * S; Pt.Add(Main[I0 + U] + (X * FMath::Cos(An) + Y * FMath::Sin(An)) * Rd * FMath::Sin(S * PI)); }
				Line(B, Jag(Pt, R, 0.10f, 2), Eye, 0.42f * Kk, 0.30f * Kk, TiaLanh * 0.8f);
			}
			for (int32 J = 0; J < 6; ++J) // nhánh mảnh tách khỏi thân, chĩa về phía trước
			{
				const FVector Q = Main[Rt0.RandRange(2, Nm - 3)], V = (F + (X * Rt0.FRandRange(-1.f, 1.f) + Y * Rt0.FRandRange(-1.f, 1.f)) * 0.8f).GetSafeNormal();
				Line(B, Jag({ Q, Q + V * Rt0.FRandRange(50.f, 150.f) }, Rt0, 0.15f, 4), Eye, 0.75f * Kk, 0.08f, TiaLanh * Loe);
			}
			for (int32 J = 0; Beam.bHit && J < 7; ++J) // chỗ trúng: vài tia bò sát mặt
			{
				FVector V = R.VRand(); V = (V - Beam.Normal * FVector::DotProduct(V, Beam.Normal)).GetSafeNormal() + Beam.Normal * R.FRandRange(0.03f, 0.25f);
				Line(B, Jag({ Beam.End + Beam.Normal * 4.f, Beam.End + Beam.Normal * 4.f + V.GetSafeNormal() * R.FRandRange(70.f, 200.f) }, R, 0.16f, 5), Eye, 0.6f * Kk, 0.08f, TiaLanh * 0.8f);
			}
			const float Fl = 0.75f + 0.25f * R.FRand();
			Lights[0]->SetWorldLocation(P + F * 40.f); L0 = 32.f * Kk * Loe * Fl;
			Lights[1]->SetWorldLocation(Beam.End + Beam.Normal * 110.f); L1 = (45.f * Kk * Loe + 130.f * FMath::Exp(-Be * 14.f)) * Fl;
		}
		Beam.Age += Dt;
		if (Beam.Age > BigHold + 0.5f) { Beam.Age = -1.f; }
	}
	if (L0 > 0.f) { Lights[0]->SetIntensity(L0); }
	Lights[1]->SetAttenuationRadius(L1 > 0.f ? 2200.f : 900.f);
	if (L1 > 0.f) { Lights[1]->SetIntensity(L1); }
}

void UDVKPhep::TickChunks(FBuf& B, float Dt)
{
	for (int32 I = Chunks.Num() - 1; I >= 0; --I)
	{
		FChunk& C = Chunks[I];
		C.Age += Dt;
		if (C.Age > 2.2f) { Chunks.RemoveAtSwap(I); continue; }
		C.V.Z -= 980.f * Dt; C.P += C.V * Dt;
		if (C.P.Z < C.Floor + C.S * 0.5f && C.V.Z < 0.f) { C.P.Z = C.Floor + C.S * 0.5f; C.V = FVector(C.V.X * 0.4f, C.V.Y * 0.4f, -C.V.Z * 0.25f); C.W *= 0.4f; }
		C.An += C.W * Dt;
		Rock(B, C.P, C.S * (1.f - SsLon(1.6f, 2.2f, C.Age)), FQuat(C.Ax, C.An), I);
	}
	// Rung máy: mạnh lúc phóng, rồi rung nhẹ khi đứng gần lốc.
	UCameraComponent* Cam = K->FindComponentByClass<UCameraComponent>();
	if (!Cam) { return; }
	if (USpringArmComponent* Arm = K->FindComponentByClass<USpringArmComponent>())
	{
		// Sét lớn: máy lùi, dạt phải và lên cao để thấy trọn thân tia, xong thì về chỗ cũ.
		if (ArmLen <= 0.f) { ArmLen = Arm->TargetArmLength; ArmOff = Arm->SocketOffset; }
		const bool bWide = Big == SetLon || Beam.Age >= 0.f;
		if (bWide || Wide > 0.f)
		{
			Wide = FMath::FInterpConstantTo(Wide, bWide ? 1.f : 0.f, Dt, bWide ? 1.6f : 1.3f);
			const float A = SsLon(0.f, 1.f, Wide);
			Arm->TargetArmLength = ArmLen + 95.f * A;
			Arm->SocketOffset = ArmOff + FVector(0.f, 95.f, 75.f) * A;
		}
	}
	const float Was = Shake;
	Shake = FMath::Max(0.f, Shake - Dt / 0.6f);
	const float Roar = LocT > LocFire && LocT < LocStay + LocExt ? (LocE > 0.f ? 0.16f : 0.10f) : 0.f, A = Shake * Shake * ShakeAt * 1.2f + Roar, W = Clock * 2.f * PI;
	if (Was > 0.f || Roar > 0.f || bShook) { Cam->SetRelativeLocation(FVector(0.f, 3.6f * FMath::Sin(W * 15.f), 4.6f * FMath::Sin(W * 11.f + 1.f)) * A); }
	bShook = A > 0.f;
}
