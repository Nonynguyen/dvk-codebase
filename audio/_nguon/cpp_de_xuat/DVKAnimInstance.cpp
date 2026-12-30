#include "DVKAnimInstance.h"
#include "Animation/AnimSequence.h"
#include "AnimationRuntime.h"
#include "DVKKnight.h"
#include "Components/SkeletalMeshComponent.h"

void UDVKNotify_SlashPeak::Notify(USkeletalMeshComponent* MeshComp, UAnimSequenceBase*, const FAnimNotifyEventReference&)
{
	if (ADVKKnight* K = MeshComp ? Cast<ADVKKnight>(MeshComp->GetOwner()) : nullptr) { K->OnSlashPeak(); }
}

void FDVKNode_Locomotion::Update_AnyThread(const FAnimationUpdateContext& Context)
{
	const float Dt = Context.GetDeltaTime();
	if (bHoldIdle) { IdleTime = 0.f; MoveAlpha = 0.f; Phase = 0.f; return; }
	if (Idle && Idle->GetPlayLength() > 0.f)
	{
		IdleTime = FMath::Fmod(IdleTime + Dt, Idle->GetPlayLength());
	}
	// Số vòng bước mỗi giây: nội suy giữa walk và run, chậm dần theo tốc độ khi dưới tốc độ đi.
	const float WalkRate = Walk ? 1.f / FMath::Max(Walk->GetPlayLength(), 0.01f) : 1.f;
	const float RunRate = Run ? 1.f / FMath::Max(Run->GetPlayLength(), 0.01f) : WalkRate;
	const float A = FMath::Clamp((Speed - WalkSpeed) / FMath::Max(RunSpeed - WalkSpeed, 1.f), 0.f, 1.f);
	const float Low = FMath::Clamp(Speed / WalkSpeed, 0.35f, 1.f);
	MoveAlpha = FMath::FInterpConstantTo(MoveAlpha, Speed > 5.f ? 1.f : 0.f, Dt, 5.f);
	float Rate = FMath::Lerp(WalkRate, RunRate, A) * Low;
	if (WalkClipSpeed > 0.f && RunClipSpeed > 0.f)
	{
		// Quãng đường một vòng bước của clip (cm). Vòng/giây = tốc độ thật / quãng đường, nên chân không trượt ở mọi tốc độ.
		const float Stride = FMath::Lerp(WalkClipSpeed / WalkRate, RunClipSpeed / RunRate, A);
		Rate = FMath::Max(Speed / FMath::Max(Stride, 1.f), 0.35f * WalkRate);
	}
	const float Next = Phase + Dt * Rate;
	constexpr float Early = 0.06f; // đếm sớm 40 đến 50 ms: đo trong game thấy tiếng bước ra sau lúc gót chạm 47 ms (đi), 59 ms (chạy)
	StepCount += FMath::FloorToInt((Next + Early) * 2.f) - FMath::FloorToInt((Phase + Early) * 2.f); // trái ở pha 0, phải ở 0,5
	Phase = FMath::Frac(Next);
	if (MoveAlpha <= 0.f) { Phase = 0.f; }
}

void FDVKNode_Locomotion::Evaluate_AnyThread(FPoseContext& Output)
{
	struct FItem { UAnimSequence* Seq; float W; double T; };
	const float A = FMath::Clamp((Speed - WalkSpeed) / FMath::Max(RunSpeed - WalkSpeed, 1.f), 0.f, 1.f);
	const float Move = FMath::SmoothStep(0.f, 1.f, MoveAlpha);
	const FItem Items[3] = {
		{ Idle, 1.f - Move, IdleTime },
		{ Walk, Move * (1.f - A), Walk ? Phase * Walk->GetPlayLength() : 0.f },
		{ Run,  Move * A,         Run ? Phase * Run->GetPlayLength() : 0.f } };

	Output.ResetToRefPose();
	float Acc = 0.f;
	for (const FItem& It : Items)
	{
		if (!It.Seq || It.W < 0.001f || It.Seq->GetSkeleton() == nullptr) { continue; }
		FPoseContext Tmp(Output);
		Tmp.ResetToRefPose();
		FAnimationPoseData TmpData(Tmp);
		It.Seq->GetAnimationPose(TmpData, FAnimExtractContext(It.T, false, {}, true));
		if (Acc <= 0.f)
		{
			Output = Tmp;
		}
		else
		{
			FPoseContext Prev(Output);
			Prev = Output;
			const FAnimationPoseData P0(Prev);
			const FAnimationPoseData P1(Tmp);
			FAnimationPoseData Out(Output);
			FAnimationRuntime::BlendTwoPosesTogether(P0, P1, Acc / (Acc + It.W), Out);
		}
		Acc += It.W;
	}
	if (Upper && UpperWeight > 0.001f && Upper->GetSkeleton()) { ApplyUpper(Output); }
}

void FDVKNode_Locomotion::ApplyUpper(FPoseContext& Output) const
{
	FPoseContext Top(Output);
	Top.ResetToRefPose();
	FAnimationPoseData TopData(Top);
	Upper->GetAnimationPose(TopData, FAnimExtractContext((double)UpperTime, false, {}, false));

	const FBoneContainer& BC = Output.Pose.GetBoneContainer();
	const int32 SpineMesh = BC.GetPoseBoneIndexForBoneName(TEXT("spine_01"));
	if (SpineMesh == INDEX_NONE) { return; }
	const FCompactPoseBoneIndex Spine = BC.MakeCompactPoseIndex(FMeshPoseBoneIndex(SpineMesh));
	const int32 N = Output.Pose.GetNumBones();
	TArray<float, TInlineAllocator<200>> W; W.SetNumZeroed(N);
	TArray<FQuat, TInlineAllocator<200>> Base, Over, Res; Base.SetNum(N); Over.SetNum(N); Res.SetNum(N);
	for (const FCompactPoseBoneIndex I : Output.Pose.ForEachBoneIndex())
	{
		const int32 K = I.GetInt();
		const FCompactPoseBoneIndex Par = Output.Pose.GetParentBoneIndex(I);
		const bool bRoot = !Par.IsValid();
		const int32 P = bRoot ? 0 : Par.GetInt();
		FTransform& L = Output.Pose[I];
		const FTransform& T = Top.Pose[I];
		// Tăng dần qua ba đốt sống để eo không vặn gắt ở một khớp.
		W[K] = I == Spine ? 1.f / 3.f : (!bRoot && W[P] > 0.f ? FMath::Min(1.f, W[P] + 1.f / 3.f) : 0.f);
		Base[K] = bRoot ? L.GetRotation() : Base[P] * L.GetRotation();
		Over[K] = bRoot ? T.GetRotation() : Over[P] * T.GetRotation();
		const float A = W[K] * UpperWeight;
		if (A <= 0.f || bRoot) { Res[K] = bRoot ? L.GetRotation() : Res[P] * L.GetRotation(); continue; }
		Res[K] = FQuat::Slerp(Base[K], Over[K], A);
		L.SetRotation((Res[P].Inverse() * Res[K]).GetNormalized());
		L.SetTranslation(FMath::Lerp(L.GetTranslation(), T.GetTranslation(), A));
	}
}

void FDVKAnimProxy::Sync(UAnimInstance* InAnimInstance)
{
	const UDVKAnimInstance* A = CastChecked<UDVKAnimInstance>(InAnimInstance);
	Loco.Idle = A->Idle;
	Loco.Walk = A->Walk;
	Loco.Run = A->Run;
	Loco.WalkSpeed = A->WalkSpeed;
	Loco.RunSpeed = A->RunSpeed;
	Loco.WalkClipSpeed = A->WalkClipSpeed;
	Loco.RunClipSpeed = A->RunClipSpeed;
	Loco.Speed = A->SmoothedSpeed;
	Loco.bHoldIdle = A->bHoldIdle;
	Loco.Upper = A->Upper;
	Loco.UpperTime = A->UpperTime;
	Loco.UpperWeight = A->UpperWeight;
}

void FDVKAnimProxy::Initialize(UAnimInstance* InAnimInstance)
{
	Slot.SlotName = TEXT("DefaultSlot");
	Slot.bAlwaysUpdateSourcePose = true;
	Slot.Source.SetLinkNode(&Loco);
	Sync(InAnimInstance);
	FAnimInstanceProxy::Initialize(InAnimInstance);
}

void FDVKAnimProxy::PreUpdate(UAnimInstance* InAnimInstance, float DeltaSeconds)
{
	FAnimInstanceProxy::PreUpdate(InAnimInstance, DeltaSeconds);
	Sync(InAnimInstance);
}

void FDVKAnimProxy::PostUpdate(UAnimInstance* InAnimInstance) const
{
	FAnimInstanceProxy::PostUpdate(InAnimInstance);
	CastChecked<UDVKAnimInstance>(InAnimInstance)->StepCount = Loco.StepCount;
}

void UDVKAnimInstance::FadeUpper(float Out)
{
	if (!Upper) { return; }
	UpperPeak = -1.f;
	UpperOut = FMath::Max(Out, 0.01f);
	UpperTime = FMath::Max(UpperTime, Upper->GetPlayLength() - UpperOut * FMath::Clamp(UpperWeight, 0.05f, 1.f));
}

void UDVKAnimInstance::NativeUpdateAnimation(float DeltaSeconds)
{
	Super::NativeUpdateAnimation(DeltaSeconds);
	const APawn* Pawn = TryGetPawnOwner();
	const float Target = Pawn ? Pawn->GetVelocity().Size2D() : 0.f;
	SmoothedSpeed = bHoldIdle ? 0.f : FMath::FInterpTo(SmoothedSpeed, Target, DeltaSeconds, 12.f);
	if (Target < 1.f && SmoothedSpeed < 3.f) { SmoothedSpeed = 0.f; }
	if (Upper)
	{
		const float Len = Upper->GetPlayLength(), Before = UpperTime;
		UpperTime += DeltaSeconds;
		UpperWeight = FMath::SmoothStep(0.f, 1.f, FMath::Min(UpperTime / FMath::Max(UpperIn, 0.01f), (Len - UpperTime) / FMath::Max(UpperOut, 0.01f)));
		ADVKKnight* K = Cast<ADVKKnight>(TryGetPawnOwner());
		if (K && UpperPeak >= 0.f && Before < UpperPeak && UpperTime >= UpperPeak) { K->OnSlashPeak(); }
		if (UpperTime >= Len) { Upper = nullptr; UpperWeight = 0.f; if (K) { K->OnUpperEnd(); } }
	}
}

void UDVKAnimInstance::PlayUpper(UAnimSequence* Seq, float In, float Out, float Peak)
{
	Upper = Seq; UpperTime = 0.f; UpperWeight = 0.f; UpperIn = In; UpperOut = Out; UpperPeak = Peak;
}
