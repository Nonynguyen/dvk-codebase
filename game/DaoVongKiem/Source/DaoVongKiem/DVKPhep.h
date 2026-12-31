#pragma once
#include "CoreMinimal.h"
#include "Components/ActorComponent.h"
#include "GameFramework/Actor.h"
#include "DVKPhep.generated.h"

class ADVKKnight;
class UAnimSequence;
class UAudioComponent;
class UMaterialInstanceDynamic;
class UMaterialInterface;
class UPointLightComponent;
class UProceduralMeshComponent;
class USoundBase;
class UStaticMeshComponent;
class UTextRenderComponent;

/** Bù nhìn để thử phép: có máu, bị trúng thì giật, hết máu thì ngã rồi tự đứng dậy. */
UCLASS()
class ADVKBuNhin : public AActor
{
	GENERATED_BODY()
public:
	ADVKBuNhin();
	virtual void Tick(float Dt) override;
	/** Dir: hướng đòn bay tới, Force: độ giật. */
	void Hit(float Damage, const FVector& Dir, float Force);
	bool IsDown() const { return Down > 0.f; }
	/** Lốc cuốn: gọi mỗi khung, C là chân lốc, R là bán kính vòng bay. Thôi gọi thì rơi xuống. */
	void Catch(const FVector& C, float R) { if (!bAir) { bAir = true; AirT = 0.f; OffVel = FVector::ZeroVector; } Caught = 0.1f; CatchC = C; CatchR = R; }
	bool IsCaught() const { return bAir && Caught > 0.f; }
	bool CanCatch() const { return Down <= 0.f || bAir; }
	float Health = 100.f;
	float Wind = 0.f;   // còn dính gió bao nhiêu giây
	float Charge = 0.f; // còn tích điện bao nhiêu giây: 3 máu mỗi 0,5 s
	float Shock = 0.f;  // còn dính sét bao nhiêu giây: chỉ là dấu hiệu, không mất máu
	FTransform Body() const;
	FVector Middle() const { return Body().TransformPosition(FVector(0.f, 0.f, 105.f)); }
private:
	float Sting = 0.f;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Mesh;
	UPROPERTY() TObjectPtr<UTextRenderComponent> Text;
	FVector2D Tilt = FVector2D::ZeroVector, TiltVel = FVector2D::ZeroVector; // nghiêng, radian, theo X và Y thế giới
	float Down = 0.f;
	bool bAir = false;
	float Caught = 0.f, AirT = 0.f, CatchR = 0.f, Tumble = 0.f, AirMix = 0.f;
	FVector CatchC = FVector::ZeroVector, Off = FVector::ZeroVector, OffVel = FVector::ZeroVector;
};

/** Mode phép (-DVKPhep). Giữ chuột trái: đạn gió hai tay, 3 phát/giây. Giữ chuột phải: tia sét, 0,65 s/phát. Vừa chạy vừa bắn được. Q: lốc xoáy. E: sét lớn. */
UCLASS()
class UDVKPhep : public UActorComponent
{
	GENERATED_BODY()
public:
	UDVKPhep();
	enum { Gio = 0, Set = 1 };
	enum { Loc = 0, SetLon = 1 };
	void Hold(int32 Elem, bool bOn);
	void Spell(int32 Which);
	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;
	virtual void TickComponent(float Dt, ELevelTick Type, FActorComponentTickFunction* Fn) override;
	int32 Shots[2] = { 0, 0 }, Hits[2] = { 0, 0 }, BigShots[2] = { 0, 0 }, BigHits[2] = { 0, 0 }, Combo[2] = { 0, 0 }; // Combo: số lần tích điện, số lốc sét

private:
	struct FPuff { FVector P, V, Axis = FVector::ZeroVector; float Age = 0.f, Life = 1.f, R0 = 5.f, R1 = 10.f, Alpha = 1.f, Drag = 3.f, Rot = 0.f, Spin = 0.f, Stretch = 1.f; FLinearColor Col; int32 Tile = 0; };
	struct FSpark { FVector P, V; float Age = 0.f, Life = 0.4f, W = 0.4f; };
	struct FDart { FVector P, Dir, Start; float Dist = 0.f, Trail = 0.f; int32 Seed = 0; };
	struct FBolt { FVector End, Normal; FName Hand; float Age = 0.f; int32 Seed = 0; bool bHit = false; TWeakObjectPtr<ADVKBuNhin> On; };
	struct FChunk { FVector P, V, Ax; float S = 3.f, W = 5.f, An = 0.f, Age = 0.f, Floor = 0.f; };
	struct FBuf { TArray<FVector> V, N; TArray<int32> T; TArray<FVector2D> UV; TArray<FLinearColor> C; };

	void Body(float Dt);
	bool BodyBig(float Dt);
	void Unroot();
	void Release(int32 Which);
	void TickLoc(FBuf& B, float Dt);
	void AuraAt(FBuf& Tia, const FVector& Eye, TFunctionRef<FVector(float, float)> Ring, int32 So, float Muc, int32 Hat) const;
	void Crackle(FBuf& Tia, const FVector& Eye, const FTransform& Tr, int32 So, float Muc, int32 Hat) const;
	void Electrify();
	bool ComboBig(const FVector& P, const FVector& D);
	void DrawLocSet(FBuf& B, FBuf& Tia, const FVector& Eye, float Dt);
	void DrawBig(FBuf& B, FBuf& Tia, const FVector& Eye, float Dt);
	static void Trunk(FBuf& B, const TArray<FVector>& Pts, const FVector& Eye, float W, const FLinearColor& C, float Quang, bool bNhon = false);
	void TickChunks(FBuf& B, float Dt);
	static void Rock(FBuf& B, const FVector& P, float S, const FQuat& Q, int32 Seed);
	void Fire(int32 Elem);
	bool AimAt(FVector& Out) const;
	FVector HandAt(FName Bone) const;
	void Impact(int32 Elem, const FHitResult& H, const FVector& Dir);
	void TickDarts(float Dt);
	void Draw(float Dt);
	void DrawBolts(FBuf& B, const FVector& Eye, float Dt);
	void Puff(const FVector& P, const FVector& V, float R0, float R1, float Life, float Alpha, const FLinearColor& Col, float Drag = 3.f, const FVector& Axis = FVector::ZeroVector, float Stretch = 1.f);
	static void Quad(FBuf& B, const FVector& P, const FVector& X, const FVector& Y, const FVector& N, const FLinearColor& C, const FVector2D& UV0, const FVector2D& UV1);
	static void Line(FBuf& B, const TArray<FVector>& Pts, const FVector& Eye, float W0, float W1, const FLinearColor& C);
	static TArray<FVector> Jag(const TArray<FVector>& Pts, FRandomStream& R, float K, int32 Steps);
	void Play(const TArray<TObjectPtr<USoundBase>>& S, const FVector& At, float Vol) const;
	void SelfTest();

	UPROPERTY() TObjectPtr<ADVKKnight> K;
	UPROPERTY() TArray<TObjectPtr<UAnimSequence>> Clips;
	UPROPERTY() TArray<TObjectPtr<USoundBase>> SGio;
	UPROPERTY() TArray<TObjectPtr<USoundBase>> STrung;
	UPROPERTY() TArray<TObjectPtr<USoundBase>> SSet;
	UPROPERTY() TArray<TObjectPtr<UAnimSequence>> BigClips;
	UPROPERTY() TArray<TObjectPtr<USoundBase>> SBig; // gió lốc, tụ sét, hai tiếng sét lớn
	UPROPERTY() TObjectPtr<UAudioComponent> BigSound;
	UPROPERTY() TObjectPtr<UAudioComponent> LocSound;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> LocMesh;
	UPROPERTY() TObjectPtr<UMaterialInstanceDynamic> LocMat;
	UPROPERTY() TObjectPtr<UProceduralMeshComponent> Mesh;
	UPROPERTY() TArray<TObjectPtr<UMaterialInterface>> Mats;
	UPROPERTY() TArray<TObjectPtr<UPointLightComponent>> Lights;
	UPROPERTY() TArray<TObjectPtr<ADVKBuNhin>> Dummies;
	TSharedPtr<class SWidget> Cross;
	bool bWant[2] = { false, false };
	int32 Cur = -1, Pending = -1;
	float T = 0.f, Weight = 0.f, Since = 9.f, Yaw = 0.f, Clock = 0.f;
	TArray<FPuff> Puffs;
	TArray<FSpark> Sparks;
	TArray<FDart> Darts;
	TArray<FBolt> Bolts;
	FRandomStream Rnd;
	TArray<FChunk> Chunks;
	FBolt Beam;
	int32 Big = -1, Queue = -1;
	bool bFired = false, bLeave = false, bRooted = false, bShook = false;
	float BigT = 0.f, BigW = 0.f, Cd[2] = { 0.f, 0.f }, Shake = 0.f, ShakeAt = 1.f;
	float LocT = -1.f, LocFarM = 10.5f, LocZ = 0.f, LocHit = 0.f, LocPuff = 0.f;
	float LocE = 0.f, LocExt = 0.f; // lốc nhiễm điện 0..1, thời gian xoáy thêm
	bool bLocStill = false;         // lốc mọc tại chỗ, không bay tới
	FVector LocC = FVector::ZeroVector;
	float Wide = 0.f, ArmLen = 0.f;
	FVector ArmOff = FVector::ZeroVector;
	FVector LocAt = FVector::ZeroVector, LocDir = FVector::ForwardVector;
	bool bTest = false, bTestBig = false;
	int32 TestStep = 0, TestN[3] = { 0, 0, 0 };
	float TestSkip = 0.f, TestYaw = 0.f;
	double TestLast = 0., TestMs[3] = { 0., 0., 0. }, TestMax[3] = { 0., 0., 0. };
	void SelfTestBig();
	bool bTestCombo = false;
	void SelfTestCombo();
};
