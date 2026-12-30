#pragma once
#include "CoreMinimal.h"
#include "UObject/GCObject.h"
#include "DVKElementFX.h"
#include "DVKFireLook.h"

class AActor;
class UMeshComponent;
class FDVKFireView;
class FSceneView;
class UTexture2D;
struct FDVKFireFrame;

/** Lửa kiểu 7 (quét lửa rộng), aura và lưỡi nung cho một vũ khí cầm tay bất kỳ. Không biết gì về nhân vật hay loại vũ khí: số của từng vũ khí nằm trong FDVKFireLook và FDVKElementStrike.
 *  Chuyển từ kit/reports/FX_HEAVY/mockup_lua/index.html. Cách dùng: vfx/fire/docs/README.md.
 *  Mọi thời gian tính bằng giây thật nên không phụ thuộc tốc độ khung hình. */
class DVKFIRE_API FDVKFireSim : public FGCObject, public FDVKElementFX
{
public:
	/** Weapon: lưới của vũ khí, phần nằm giữa hai điểm Base và Tip sẽ đỏ lên. Mọi lưới khác của Owner che lửa ở sau lưng. */
	FDVKFireSim(AActor* InOwner, UMeshComponent* Weapon, const FDVKFireLook& InLook);
	virtual ~FDVKFireSim() override;
	virtual void AddReferencedObjects(FReferenceCollector& C) override;
	virtual FString GetReferencerName() const override { return TEXT("FDVKFireSim"); }
	virtual bool IsReady() const override;

	/** Mỗi khung: gốc và mũi lưỡi thật. */
	virtual void Tick(float Dt, const FVector& Base, const FVector& Tip) override;
	/** Còn Left giây nữa thì lưỡi bắt đầu quét: kiếm nóng dần lên. Gọi lại mỗi khung cũng được. */
	virtual void Warm(const FDVKElementStrike& D, float Left) override;
	/** Đường lưỡi kiếm trong không gian game: từng điểm U (0..1), gốc, mũi. Gọi mỗi khung trong lúc quét. */
	virtual void Sweep(const FDVKElementStrike& D, bool bNew, float U, TArray<FPoint>&& Path) override;
	/** Đòn dừng giữa chừng: thôi nóng. */
	virtual void Cancel() override;
	/** Bật thì kiếm nung và aura cháy nhẹ liên tục, cả khi đứng yên; chém thì bùng lên. */
	virtual void SetIdle(bool bOn) override { IdleOff = Front(Time); bIdle = bOn; IdleAt = Time; }
	/** Rung và phóng nhẹ cả khung hình lúc đâm trúng. */
	virtual void Kick() override;
	/** Số giây đường cháy đi từ mũi tới gốc lưỡi khi bật. */
	virtual float SpreadTime() const override;

private:
	struct FStroke { FDVKElementStrike D; float T0 = 0.f, T90 = -1.f; bool bDone = false; FVector C, Fw; TArray<FPoint> W; TArray<FVector2f> S; }; // S: giây, U
	struct FHeat { int32 Id; double Heat; float T0, From, Cut; bool bLive; };
	struct FPast { float T; FVector B, P; };
	struct FCam;
	struct FNode;
	struct FOut;

	bool Build(const FSceneView& View, FDVKFireFrame& F);
	FVector Blade(float T, float U) const;
	float Hot(float T, float Ra, float Rb) const;
	/** Đường cháy lúc bật: 1 ở mũi, 0 ở gốc lưỡi. */
	float Front(float T) const;
	/** Mức cháy khi không chém tại điểm U của lưỡi, 0..1. */
	float Lit(float T, float U) const;
	void DrawStroke(FOut& O, const FStroke& S) const;
	void DrawAura(FOut& O) const;
	static float Reach(const FStroke& S, float U);

	AActor* K;
	FDVKFireLook Look;
	TSharedPtr<FDVKFireView, ESPMode::ThreadSafe> View;
	TArray<TObjectPtr<UTexture2D>> Tex;
	TArray<FStroke> Strokes;
	TArray<FHeat> Heats;
	TArray<FPast> Past;
	float Time = 0.f, KickAt = -10.f, KickPower = 0.f, IdleAt = -10.f, IdleOff = 2.f, Flow = 0.f, FlowRate = 1.f;
	bool bIdle = false;
};
