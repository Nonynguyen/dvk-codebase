#pragma once
#include "CoreMinimal.h"
#include "UObject/GCObject.h"

class ADVKKnight;
class USoundBase;
class UAudioComponent;
class UAnimMontage;
class FDVKAudioLog;

/** Mọi âm của demo: nền theo vùng, bước chân, tiếng trong động tác. Không phải UObject; ADVKKnight giữ và gọi Tick. */
class FDVKAudio : public FGCObject
{
public:
	explicit FDVKAudio(ADVKKnight* InKnight);
	virtual ~FDVKAudio() override;
	void Tick(float Dt);
	int32 Whooshes = 0; // bài thử so với SlashPeaks: mỗi đòn đúng một tiếng
	int32 Footsteps = 0;

	virtual void AddReferencedObjects(FReferenceCollector& C) override;
	virtual FString GetReferencerName() const override { return TEXT("FDVKAudio"); }

private:
	void TickBeds(float Dt);
	void TickSteps();
	void TickClip(FName Clip, float From, float To, bool bUpperOnly);
	void CutWhoosh();
	void Step(float Volume);
	FName Surface(const FVector& Foot, FString& Why) const;
	static int32 Zone(const FVector& At);
	FName GroundAt(const FVector& Foot) const;
	UAudioComponent* Play(FName Group, const FVector& At, float Volume, USceneComponent* Attach = nullptr);

	ADVKKnight* K;
	TMap<FName, TArray<TObjectPtr<USoundBase>>> Sounds;
	TMap<FName, int32> Last;
	TArray<TObjectPtr<UAudioComponent>> Beds;
	float BedLevel[4] = { 0.f, 0.f, 0.f, 0.f };
	TObjectPtr<UAudioComponent> Whoosh;
	float WhooshPeak = 0.f;
	TWeakObjectPtr<UAnimMontage> Cur;
	float CurPos = 0.f;
	float UpperPos = 0.f;
	bool bUpper = false;
	int32 SeenSteps = 0;
	double LastStep = -1.0;
	TArray<ANSICHAR> GroundMap; // lớp nhìn thấy của địa hình, ô 1 m
	FName Src; // clip đang phát âm, cho nhật ký
	FString Ground;
	TUniquePtr<FDVKAudioLog> Log; // chỉ có khi chạy với -DVKRecord
};
