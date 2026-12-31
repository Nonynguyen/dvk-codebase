#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "InputCoreTypes.h"
#include "DVKTestDriver.generated.h"

class ADVKKnight;
class APlayerController;
class UAnimMontage;

/**
 * Người lái tự động, chỉ chạy khi có -DVKTest. Bơm phím thật qua PlayerController::InputKey để thử cả Enhanced Input.
 *  -DVKFast            tăng tốc thời gian 6 lần khi đi đường (phần chém luôn ở tốc độ thật)
 *  -DVKMode=all|route|slash|shots|char|walls
 *  -DVKOut=<thư mục>   mặc định kit/reports/MOCK/ue
 */
UCLASS()
class ADVKTestDriver : public AActor
{
	GENERATED_BODY()
public:
	ADVKTestDriver();
	virtual void BeginPlay() override;
	virtual void Tick(float DeltaSeconds) override;

private:
	struct FStep
	{
		FString Name;
		TFunction<void()> Enter;
		TFunction<bool()> Run; // true = xong
	};
	TArray<FStep> Steps;
	int32 StepIdx = 0;
	bool bEntered = false;
	double StepReal = 0;   // giây thật từ đầu bước
	double StepGame = 0;   // giây trong game từ đầu bước

	void Add(const FString& Name, TFunction<void()> Enter, TFunction<bool()> Run);
	void AddWait(float RealSeconds);
	void AddShot(const FString& Name, FVector LookAt, float Pitch = -4.f, float Settle = 2.5f);
	void AddGoto(int32 Idx, bool bRun);
	void AddSlashTests();
	void AddControlTests();
	/** Map phẳng: đứng, đi, chạy, từng clip phím 1-0, chụp ảnh và đo tốc độ, trượt chân. */
	void AddAnimTests();
	FVector FootPrev[2];
	FVector Slot1 = FVector::ZeroVector;
	FString ComboLog;
	double ComboT0 = -1.0;
	int32 ShotN = 0;
	TArray<float> Slip; float SlipDt = 0.f;
	FVector Plant[2];
	bool bPlant[2] = { false, false };
	float PlantMax[2] = { 0.f, 0.f };
	float BallMin = 1e9f;
	void AddWallTests();
	void AddDashTests(); void AddSpearTests(); // DVKDash.cpp
	void AddLangTests();
	void AddSwapTests(); // DVKLangTest.cpp
	void AddPortraits();
	void GroundCheck();
	float SlashLen() const;
	void AddTeleport(int32 Idx);

	void Key(const FKey& K, bool bDown);
	bool IsDown(const FKey& K) const;
	void Out(const FString& Line);
	void Shot(const FString& Name);
	void SetFast(bool bFast);
	void SaveFiles();
	float Feet() const;

	UFUNCTION() void OnMontageStarted(UAnimMontage* Montage);

	UPROPERTY() TObjectPtr<ADVKKnight> Knight;
	UPROPERTY() TObjectPtr<APlayerController> PC;
	FString OutDir;
	TMap<FKey, TPair<bool, uint64>> Want;
	TArray<FString> Lines;
	TArray<FString> SlashCsv;
	TArray<FString> RouteCsv;
	TArray<float> FrameMs;
	int32 MontageStarts = 0;
	int32 Teleports = 0;
	int32 StuckCount = 0;
	int32 FallEvents = 0;
	bool bWasFalling = false;
	float MinFeet = 1e9f;
	float MinArm = 1e9f;
	int32 ArmShort = 0;
	double RouteGameTime = 0;
	double RouteDist = 0;
	FVector LastPos = FVector::ZeroVector;
	bool bOnRoute = false;
	void AddTreeTest(int32 Idx);
	void AddClip();
	void AddAudio();
	FVector TreeAt = FVector::ZeroVector;
	float ArmLo = 0.f, ArmHi = 0.f, ArmJump = 0.f, ArmLast = 0.f;
	// trạng thái của bước đi đường
	float Best = 0;
	double BestAt = 0;
	double DetourUntil = 0;
	int32 Tries = 0;
	// trạng thái của bước chém
	int32 S0 = 0, M0 = 0, E0 = 0;
	bool bClicked = false;
	double ClickAt = 0;
	FVector Slot0 = FVector::ZeroVector;
	float SwordRange = 0;
	float TipReach = 0;
	float PlantAcc = 0.f, PlantBin = 0.f, PlantT0 = 0.f, PlantSum[4] = { 0.f, 0.f, 0.f, 0.f };
	FVector PlantLast[4];
	FString PlantTrace;
	FVector IdleTip0 = FVector::ZeroVector, IdleTip1 = FVector::ZeroVector;
	float TipZMin = 0, TipZMax = 0, HandMin = 0, HandMax = 0, IdleDrift = 0;
	bool bIdleInit = false;
	float TipLow = 1e9f;
};
