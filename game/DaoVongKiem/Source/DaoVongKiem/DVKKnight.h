#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "InputActionValue.h"
#include "DVKKnightSetup.h"
#include "DVKKnight.generated.h"

class USpringArmComponent;
class UCameraComponent;
class UStaticMeshComponent;
class UInputAction;
class UInputMappingContext;
class UAnimMontage;
class UAnimSequence;
class USoundBase;

UCLASS()
class ADVKKnight : public ACharacter
{
	GENERATED_BODY()
	friend class FDVKHeavyFX;
public:
	ADVKKnight();

	UPROPERTY(EditDefaultsOnly, Category = "DVK") float WalkSpeed = 180.f;
	UPROPERTY(EditDefaultsOnly, Category = "DVK") float RunSpeed = 420.f;
	UPROPERTY(EditDefaultsOnly, Category = "DVK") float LookSensitivity = 0.07f;
	/** Tốc độ xoay camera khi đẩy hết cần phải, độ/giây. */
	UPROPERTY(EditDefaultsOnly, Category = "DVK") FVector2D PadLookRate = FVector2D(170.f, 110.f);

	bool IsSlashing() const { return bSlashing; }
	/** Tùy chỉnh của người chơi, lưu trong GameUserSettings.ini mục [DVK]. */
	float MouseScale = 1.f;      // 0,1 đến 4 lần
	bool HasSpear() const { return bSpear; }
	bool HasMagic() const { return Phep != nullptr; }
	bool bInvertPadY = false;
	bool bInvertPadX = false;
	int32 GetComboIndex() const { return ComboIdx; }
	bool IsRunHeld() const { return bRunHeld; }
	bool HasRealMesh() const { return bRealMesh; }
	/** Hủy đòn giữa chừng (dùng khi bị ngắt; bài thử cũng gọi). */
	void InterruptSlash();
	UAnimMontage* GetSlashMontage() const { return SlashMontage; }
	void SetSlashMontage(UAnimMontage* M) { SlashMontage = M; }
	USpringArmComponent* GetArm() const { return Arm; }
	UStaticMeshComponent* GetSword() const { return Sword; }
	const UDVKKnightSetup* GetSetup() const { return Setup; }

	// Bộ đếm cho bài thử.
	int32 SlashRequests = 0;
	int32 SlashStarts = 0;
	int32 SlashEnds = 0;
	int32 SlashInterrupts = 0;
	int32 SlashPeaks = 0;
	int32 DashStarts = 0;
	float LastPeakTime = -1.f;
	void OnSlashPeak();
	void OnUpperEnd() { ++SlashEnds; }
	virtual void Tick(float DeltaSeconds) override;

protected:
	virtual void PostInitializeComponents() override;
	virtual void BeginPlay() override;
	virtual void PawnClientRestart() override;
	virtual void SetupPlayerInputComponent(UInputComponent* PlayerInputComponent) override;

private:
	void BuildInput();
	void LoadVisuals();
	void OnMove(const FInputActionValue& V);
	void OnLook(const FInputActionValue& V);
	void OnRunStart();
	void OnRunStop();
	void OnSlash();
	void OnHeavy();
	void OnSlashOff();
	void OnHeavyOff();
	void OnLoc();
	void OnSetLon();
	void OnLookPad(const FInputActionValue& V);
	/** F hoặc D-pad xuống: đứng chống kiếm; bấm lần nữa để nhấc lên. */
	void OnPlant();
	void OnSlow();
	void OnFire();
	void OnLegend();
	void OnWeather();
	void LoadOptions();
	void SaveOptions() const;
	/** Bảng phím đang ẩn thì lần bấm đầu chỉ mở bảng, để không đổi cài đặt mà không biết. */
	bool OptionsVisible();
	void OnMouseSlower();
	void OnMouseFaster();
	void OnInvertPadY();
	void OnInvertPadX();
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;
	void OnJump();
	// Lướt né 8 hướng, DVKDash.cpp.
	void LoadDash();
	void OnDash();
	bool TryDash();
	/** true: đã nối sang đòn chém. */
	bool TickDash(float DeltaSeconds, float T);
	bool LeaveDash();
	void EndDash();
	void DashSound(int32 I, float Volume) const;
	void OnMoveStop();
	/** Phát một động tác toàn thân; bLock: khóa điều khiển tới khi xong. */
	bool PlayMove(const FDVKMove& Mv, float Start, bool bLock, float BlendIn = -1.f);
	/** Phát đòn thứ Index của chuỗi chuột trái, xoay theo hướng đang đẩy. */
	bool PlayCombo(int32 Index, float BlendIn = -1.f);
	static float ChainAt(const FDVKMove& Mv);
	int32 UpperNext() const;
	/** Capsule chạy đúng tốc độ do Tick đặt, không ma sát. */
	void SetDrive(bool bOn);
	void OnStopEnded(UAnimMontage* Montage, bool bInterrupted);
	void OnQuit();
	void RefreshSpeed();
	void FinishSlash(bool bInterrupted);
	void OnMontageEnded(UAnimMontage* Montage, bool bInterrupted);
	void OnSlashWatchdog();
	/** Phím 1-0: phát từng clip để xem; T: quay chậm; H: ẩn hiện hướng dẫn. */
	void BindTestKeys(UInputComponent* PIC);
	void PlayTestClip(int32 Index);
	void ShowTestHelp();

	UPROPERTY(VisibleAnywhere) TObjectPtr<USpringArmComponent> Arm;
	UPROPERTY(VisibleAnywhere) TObjectPtr<UCameraComponent> Camera;
	UPROPERTY(VisibleAnywhere) TObjectPtr<UStaticMeshComponent> Sword;
	UPROPERTY(VisibleAnywhere) TObjectPtr<UStaticMeshComponent> Hair;
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "DVK", meta = (AllowPrivateAccess = "true")) TObjectPtr<USkeletalMeshComponent> HairSk;
	UPROPERTY(VisibleAnywhere) TObjectPtr<UStaticMeshComponent> PlaceholderBody;
	UPROPERTY(VisibleAnywhere) TObjectPtr<UStaticMeshComponent> PlaceholderNose;

	UPROPERTY(Transient) TObjectPtr<UInputMappingContext> IMC;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Move;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Look;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Run;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Slash;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Quit;
	UPROPERTY(Transient) TObjectPtr<UAnimMontage> SlashMontage;
	UPROPERTY(Transient) TObjectPtr<UAnimMontage> SlashMoveMontage;
	UPROPERTY(Transient) TObjectPtr<UAnimMontage> ActiveSlash;
	UPROPERTY(Transient) TObjectPtr<UDVKKnightSetup> Setup;
	UPROPERTY(Transient) TObjectPtr<class UDVKPhep> Phep; // mode phép, -DVKPhep
	UPROPERTY(Transient) TArray<TObjectPtr<UStaticMeshComponent>> Accessories;

	UPROPERTY(Transient) TArray<TObjectPtr<UAnimSequence>> TestClips;
	int32 SlowStep = 0;
	float Boost = 1.f; // phím V (không có ở Shipping): chạy nhanh để soát map
	void SetBoost(float B);
	int32 MagicMode = -1; // -1: theo -DVKPhep trên dòng lệnh; 0 kiếm, 1 phép: do phím P đặt
	bool WantsMagic() const;
	/** Phím P: thay nhân vật tại chỗ, kiếm sang phép hoặc ngược lại. */
	void OnSwapMode();
	void SwapMode();
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Heavy;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Jump;
	UPROPERTY(Transient) TObjectPtr<UAnimMontage> StopMontage;
	const FDVKMove* Drive = nullptr; // trỏ vào Setup
	FVector DriveDir = FVector::ForwardVector;
	float JumpSpeed = 0.f;
	float Kick = 0.f;        // độ giật camera còn lại, 1 = vừa trúng đỉnh đòn mạnh nhất
	float HipLast = 102.f, ArmRate = 0.f; // hạ tâm máy khi quỳ
	int32 PlantState = 0; // 0 không, 1 đang chống xuống, 2 đứng chống, 3 đang nhấc lên
	TSharedPtr<class SDVKLegend> Legend;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_LookPad;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Plant;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Slow;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Fire;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Legend;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Weather;
	UPROPERTY(Transient) TObjectPtr<UInputAction> IA_Dash;
	UPROPERTY(Transient) TArray<FDVKMove> DashMoves; // 0 tới, mỗi bước +45 độ sang phải
	UPROPERTY(Transient) TArray<TObjectPtr<USoundBase>> DashSounds;
	int32 DashIdx = -1;       // -1: không lướt
	double DashWant = -1.0;   // lúc bấm lướt gần nhất, giữ 0,3 s chờ được phép
	bool bDashSlash = false;  // đã bấm chém trong lúc lướt
	bool bDashLanded = false;
	float MovedTime = 0.f;
	bool bWantStop = false;
	bool bSpear = false;       // cầm giáo
	bool bHeavyQueued = false; // đã bấm đòn mạnh, chờ hết đòn đang đánh
	static FVector2D PathAt(const FDVKMove& Mv, float T);
	bool PlayHeavy(float Start, float BlendIn);
	void SpearSound(const TCHAR* Name, float Volume) const;
	int32 ComboIdx = -1;      // đòn đang phát, -1: không trong chuỗi
	bool bComboQueued = false; // đã bấm tiếp, chờ tới điểm nối
	bool bUpperChain = false;  // chém khi đang đi và đã bấm tiếp
	FVector WishDir = FVector::ZeroVector;
	double WishTime = -1.0;
	FRotator FaceTarget = FRotator::ZeroRotator;
	TSharedPtr<class FDVKAudio> Audio;
	TSharedPtr<class FDVKHeavyFX> HeavyFX; // tắt bằng -DVKKhongFX
	bool bHelp = true;

	bool bSlashing = false;
	bool bRunHeld = false;
	bool bRealMesh = false;
	FTimerHandle SlashTimer;
	float SlashStartTime = 0.f;
};
