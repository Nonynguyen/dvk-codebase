// Chém mạnh AS_SlashHeavy: bản thử, chỉ chạy khi có -DVKHeavyFX. Số riêng của clip này, vũ khí khác không dùng.
#include "DVKHeavyFX.h"
#include "DVKKnight.h"
#include "DVKKnightSetup.h"
#include "DaoVongKiem.h"
#include "Animation/AnimInstance.h"
#include "Animation/AnimMontage.h"
#include "Components/AudioComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "GameFramework/PlayerController.h"
#include "HAL/IConsoleManager.h"

namespace
{
	// Giây trong clip AS_SlashHeavy: rời đất 0,65; chạm đất 1,25; mũi kiếm qua đầu 1,28; bổ xuống hết 1,353 (đo từ am_khung.csv).
	constexpr float TCharge = 0.65f, TRumble = 0.90f, TTrail = 1.20f, TLand = 1.25f, TCutFrom = 1.283f, TPeak = 1.353f, TTrailEnd = 1.42f, Lead = 0.054f; // Lead: 0,03 s thật lúc clip chạy 1,8 lần
	// Nhịp theo video mẫu (giây trong clip, tốc độ): lấy đà gọn, lơ lửng, bổ thật nhanh, giữ dáng cuối, đứng dậy.
	constexpr float Beat[][2] = { { 0.f, 1.25f }, { 0.60f, 1.25f }, { 0.75f, 0.95f }, { 1.00f, 0.45f }, { 1.17f, 0.42f }, { 1.22f, 1.8f }, { 1.353f, 1.8f }, { 1.36f, 0.55f }, { 1.60f, 0.75f }, { 1.80f, 1.15f }, { 9.f, 1.15f } };
	float BeatAt(float T)
	{
		for (int32 I = 1; I < (int32)UE_ARRAY_COUNT(Beat); ++I) { if (T < Beat[I][0]) { return FMath::GetMappedRangeValueClamped(FVector2f(Beat[I - 1][0], Beat[I][0]), FVector2f(Beat[I - 1][1], Beat[I][1]), T); } }
		return 1.f;
	}
	constexpr float TrailLife = 0.24f;
	TAutoConsoleVariable<float> CVarHold(TEXT("dvk.HeavyFX.Hold"), 0.10f, TEXT("Khựng ở đỉnh đòn, giây"));
}

void FDVKHeavyFX::HeavyTick(float Dt, UAnimInstance* AI)
{
	Power = 1.f; TrailAge = TrailLife;
	const float Now = AI->Montage_GetPosition(K->ActiveSlash);
	if (Pos < 0.f || Now < Pos) { Pos = -0.001f; Trail.Reset(); }
	Events(Pos, Now);
	if (Now >= TTrail && Now <= TTrailEnd) { Trail.Add({ Base, Tip, 0.f, Now }); }
	HeatGoal = Now < TCharge ? 0.f : Now < TPeak ? FMath::Lerp(0.12f, 0.75f, FMath::Clamp((Now - TCharge) / 0.55f, 0.f, 1.f)) : FMath::Max(0.f, 1.f - (Now - TPeak) / 0.95f);
	// Tàn lửa rơi khỏi lưỡi khi đang nóng.
	EmberDebt += Dt * Heat * (Now < TPeak ? 55.f : 34.f);
	for (; EmberDebt >= 1.f; EmberDebt -= 1.f) { Emit(EKind::Ember, FMath::Lerp(Base, Tip, FMath::FRandRange(0.1f, 1.f)), FMath::VRand() * 38.f + FVector(0, 0, 30.f), FMath::FRandRange(0.5f, 1.3f), FMath::FRandRange(0.7f, 1.5f)); }
	Pos = Now;
	Rate = UseBeat() ? BeatAt(Now) : 1.f;
	if (Hold > 0.f) { Hold -= Dt; Rate = 0.04f; }
	AI->Montage_SetPlayRate(K->ActiveSlash, K->Drive->PlayRate * Rate);
}

void FDVKHeavyFX::Events(float From, float To)
{
	const auto Hit = [From, To](float T) { return From < T && To >= T; };
	if (Hit(TRumble)) { Rumble = Sound(TEXT("gam"), 0.8f, true); }
	if (Hit(TLand - Lead)) { Sound(TEXT("dap"), 0.9f, false); }
	if (Hit(TPeak - Lead)) { Sound(TEXT("xe"), 1.f, false); }
	if (Hit(TPeak + 0.05f)) { Sound(TEXT("tan"), 0.7f, true); }
	if (Hit(TLand))
	{
		for (const TCHAR* Foot : { TEXT("ball_l"), TEXT("ball_r") })
		{
			FVector P = K->GetMesh()->GetSocketLocation(Foot); P.Z = Floor + 7.f;
			for (int32 I = 0; I < 11; ++I)
			{
				const float A = FMath::FRandRange(0.f, 2.f * PI);
				Emit(EKind::Dust, P, FVector(FMath::Cos(A), FMath::Sin(A), 0.f) * FMath::FRandRange(70.f, 260.f) + FVector(0, 0, FMath::FRandRange(8.f, 42.f)), FMath::FRandRange(0.5f, 1.05f), FMath::FRandRange(11.f, 22.f));
			}
		}
	}
	if (Hit(TPeak)) { Peak(); }
}

void FDVKHeavyFX::Peak()
{
	// Vệt nằm đúng trên đường mũi kiếm vừa đi: từ lúc qua đầu (TCutFrom) tới lúc bổ xuống hết.
	FVector From = Tip + FVector(0, 0, 150.f) - K->GetActorForwardVector() * 95.f;
	for (int32 I = 0; I + 1 < Trail.Num(); ++I)
	{
		const FSample& A = Trail[I]; const FSample& Z = Trail[I + 1];
		if (A.T <= TCutFrom && Z.T > TCutFrom) { From = FMath::Lerp(A.Tip, Z.Tip, (TCutFrom - A.T) / (Z.T - A.T)); break; }
	}
	LineDir = (Tip - From).GetSafeNormal(UE_SMALL_NUMBER, FVector(0, 0, -1));
	LineAt = (From + Tip) * 0.5;
	const FVector Fw = K->GetActorForwardVector(), Rt = K->GetActorRightVector();
	UE_LOG(LogDVK, Display, TEXT("HeavyFX huong vet: truoc %.2f phai %.2f len %.2f, mui kiem tu cao %.0f xuong %.0f"), LineDir | Fw, LineDir | Rt, LineDir.Z, From.Z - Floor, Tip.Z - Floor);
	LineAge = 0.f;
	ShakeLeft = 1.f;
	ShakePower = 1.f;
	bArc = false;
	Hold = CVarHold.GetValueOnGameThread();
	HeatGoal = Heat = 1.f;
	Burst(58, 30, 1.f);
	if (K->Drive && K->Drive->Power <= 0.f)
	{
		K->Kick = 1.f;
		if (APlayerController* PC = Cast<APlayerController>(K->GetController())) { PC->PlayDynamicForceFeedback(0.8f, 0.18f, true, true, true, true); }
	}
	UE_LOG(LogDVK, Display, TEXT("HeavyFX dinh: khung %llu, huong (%.2f %.2f %.2f), hat %d"), GFrameCounter, LineDir.X, LineDir.Y, LineDir.Z, Bits.Num());
}
