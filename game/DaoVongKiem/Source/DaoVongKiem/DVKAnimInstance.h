#pragma once
#include "CoreMinimal.h"
#include "Animation/AnimInstance.h"
#include "Animation/AnimInstanceProxy.h"
#include "Animation/AnimNodeBase.h"
#include "AnimNodes/AnimNode_Slot.h"
#include "Animation/AnimNotifies/AnimNotify.h"
#include "DVKAnimInstance.generated.h"

class UAnimSequence;

/** Pha idle / walk / run theo tốc độ XY. Walk và run dùng chung một pha bước để chân không lệch nhịp. */
USTRUCT(BlueprintInternalUseOnly)
struct FDVKNode_Locomotion : public FAnimNode_Base
{
	GENERATED_BODY()

	// Proxy giữ con trỏ thô; tham chiếu GC do UDVKAnimInstance giữ.
	UAnimSequence* Idle = nullptr;
	UAnimSequence* Walk = nullptr;
	UAnimSequence* Run = nullptr;
	float WalkSpeed = 180.f;
	float RunSpeed = 420.f;
	float WalkClipSpeed = 0.f;
	float RunClipSpeed = 0.f;
	float Speed = 0.f;
	int32 StepCount = 0;
	bool bHoldIdle = false; // động tác toàn thân đang phủ: lớp dưới chờ sẵn ở khung 0 của Idle
	/** Đòn chém phủ lên thân trên (từ spine_01, trộn theo hướng xoay trong không gian lưới), chân vẫn đi hoặc chạy. */
	UAnimSequence* Upper = nullptr;
	float UpperTime = 0.f;
	float UpperWeight = 0.f;
	/** Mode phép: xoay thân trên theo tâm ngắm (độ), dùng cả chân của clip khi đứng yên, phát ngược vòng bước khi chạy lùi. */
	float UpperYaw = 0.f, UpperPitch = 0.f, UpperFull = 0.f;
	bool bReverse = false;

	virtual void Update_AnyThread(const FAnimationUpdateContext& Context) override;
	virtual void Evaluate_AnyThread(FPoseContext& Output) override;

private:
	void ApplyUpper(FPoseContext& Output) const;
	float IdleTime = 0.f;
	float MoveAlpha = 0.f; // Idle <-> Walk/Run, tuyến tính trong 0,20 s
	float Phase = 0.f;
};

/** Trộn dáng nhún với dáng chạy làm chân dài hơn khoảng hông tới đất: nâng cả thân để mũi chân không chìm dưới sàn. */
USTRUCT(BlueprintInternalUseOnly)
struct FDVKNode_FloorLift : public FAnimNode_Base
{
	GENERATED_BODY()
	FPoseLink Source;
	virtual void Initialize_AnyThread(const FAnimationInitializeContext& C) override { Source.Initialize(C); }
	virtual void CacheBones_AnyThread(const FAnimationCacheBonesContext& C) override { Source.CacheBones(C); }
	virtual void Update_AnyThread(const FAnimationUpdateContext& C) override { Source.Update(C); }
	virtual void Evaluate_AnyThread(FPoseContext& Output) override;

	/** Ép tay cầm kiếm sát người (vai, khuỷu, cổ tay). Đủ khi đứng, đi, chạy; tự rút về 0 khi tay rời dáng cầm nghỉ nên đòn chém giữ nguyên. Dựng ở a10_tay_kiem.py. */
	UAnimSequence* Idle = nullptr;
	float LocoWeight = 1.f;
	bool bTuck = true;

private:
	void TuckSwordArm(FPoseContext& Output);
	bool bTuckReady = false;
	FQuat Tuck[3], Rest[2]; // trong hệ xương cha
};

/** Đồ thị cố định bằng C++: Locomotion -> Slot DefaultSlot (AM_Slash) -> FloorLift -> Output. */
USTRUCT()
struct FDVKAnimProxy : public FAnimInstanceProxy
{
	GENERATED_BODY()
	FDVKAnimProxy() = default;
	FDVKAnimProxy(UAnimInstance* In) : FAnimInstanceProxy(In) {}

	virtual void Initialize(UAnimInstance* InAnimInstance) override;
	virtual void PostUpdate(UAnimInstance* InAnimInstance) const override;
	virtual void PreUpdate(UAnimInstance* InAnimInstance, float DeltaSeconds) override;
	virtual FAnimNode_Base* GetCustomRootNode() override { return &Lift; }
	virtual void GetCustomNodes(TArray<FAnimNode_Base*>& OutNodes) override { OutNodes.Add(&Lift); OutNodes.Add(&Slot); OutNodes.Add(&Loco); }

private:
	void Sync(UAnimInstance* InAnimInstance);
	FDVKNode_Locomotion Loco;
	FAnimNode_Slot Slot;
	FDVKNode_FloorLift Lift;
};

/** Đánh dấu lúc lưỡi nhanh nhất trong AS_Slash; A22 gắn tiếng kiếm vào đây. */
UCLASS()
class UDVKNotify_SlashPeak : public UAnimNotify
{
	GENERATED_BODY()
public:
	virtual void Notify(USkeletalMeshComponent* MeshComp, UAnimSequenceBase* Animation, const FAnimNotifyEventReference& EventReference) override;
};

UCLASS(Transient)
class UDVKAnimInstance : public UAnimInstance
{
	GENERATED_BODY()
public:
	UPROPERTY(Transient) TObjectPtr<UAnimSequence> Idle;
	UPROPERTY(Transient) TObjectPtr<UAnimSequence> Walk;
	UPROPERTY(Transient) TObjectPtr<UAnimSequence> Run;
	float WalkSpeed = 180.f;
	float RunSpeed = 420.f;
	float WalkClipSpeed = 0.f;
	float RunClipSpeed = 0.f;
	float SmoothedSpeed = 0.f;

	UPROPERTY(Transient) TObjectPtr<UAnimSequence> Upper;
	float UpperTime = 0.f, UpperWeight = 0.f, UpperIn = 0.1f, UpperOut = 0.167f, UpperPeak = -1.f;
	float UpperYaw = 0.f, UpperPitch = 0.f, UpperFull = 0.f;
	bool bReverse = false;
	bool bUpperDriven = false; // UDVKPhep tự đặt Upper, UpperTime, UpperWeight
	bool bHoldIdle = false;
	bool bTuck = true; // ép tay cầm kiếm; bản cầm giáo tắt
	int32 StepCount = 0;
	/** Rút lớp thân trên ra trong Out giây khi chuyển sang đòn toàn thân. */
	void FadeUpper(float Out);
	void PlayUpper(UAnimSequence* Seq, float In, float Out, float Peak);

	virtual void NativeUpdateAnimation(float DeltaSeconds) override;
protected:
	virtual FAnimInstanceProxy* CreateAnimInstanceProxy() override { return new FDVKAnimProxy(this); }
};
