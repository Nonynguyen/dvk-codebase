#pragma once
#include "CoreMinimal.h"
#include "UObject/GCObject.h"
#include "DVKBladePath.h"
#include "DVKElementFX.h"

class ADVKKnight;
class UAnimInstance;
class UAudioComponent;
class UMaterialInstanceDynamic;
class UMaterialInterface;
class UPointLightComponent;
class UProceduralMeshComponent;
class USoundBase;

struct FDVKStrike;
struct FDVKWeaponFX;

/** Nối hiệu ứng vào nhân vật: nhịp đòn, khựng, rung, tiếng, nét chém. Số riêng của vũ khí nằm trong FDVKWeaponFX. Chuỗi thường bật sẵn, -DVKKhongFX để tắt; chém mạnh chỉ có khi thêm -DVKHeavyFX.
 *  Chia tệp: DVKHeavyFX.cpp (nhịp, sự kiện), _Ve (vẽ nét trơn), _Manh (chém mạnh bản thử), _MayAnh (chụp nền mockup). Nguyên tố (lửa, sau này băng, sét) chỉ gọi qua FDVKElementFX. Tài liệu: vfx/README.md.
 *  Mọi hình vẽ là tấm quay về camera trong một lưới động, tính ở cuối khung vì lúc đó tư thế kiếm mới xong. */
class FDVKHeavyFX : public FGCObject
{
public:
	static TSharedPtr<FDVKHeavyFX> Make(ADVKKnight* InKnight, const FDVKWeaponFX& InWeapon);
	virtual ~FDVKHeavyFX() override;
	/** Hệ số tốc độ lúc khựng, nhân vào tốc độ capsule để chân không trượt. */
	float Rate = 1.f;
	/** Caps Lock: bật lửa, kiếm nung, aura như mockup; tắt thì chỉ còn vệt chém trơn. Đổi giữa nhát thì nhát sau mới theo. */
	void ToggleFire();
	virtual void AddReferencedObjects(FReferenceCollector& C) override;
	virtual FString GetReferencerName() const override { return TEXT("FDVKHeavyFX"); }

private:
	FDVKHeavyFX(ADVKKnight* InKnight, const FDVKWeaponFX& InWeapon);
	enum class EKind : uint8 { Spark, Ember, Dust };
	struct FBit { FVector P, V; float Age, Life, Size, Seed; EKind Kind; };
	struct FSample { FVector Base, Tip; float Age; float T; };
	struct FBuf { TArray<FVector> V; TArray<int32> I; TArray<FVector2D> UV, UW; TArray<FLinearColor> C; };

	const FDVKBladePath& PathOf(const FDVKStrike& S);
	static bool UseBeat();
	static bool Bam(); // -DVKFXBam: ghi mã băm hình, nhịp, tiếng của từng khung để so hai bản code
	void HeavyTick(float Dt, UAnimInstance* AI);
	void Plate();
	void Sweep(float Dt, float F, bool bUpper);
	void DrawStroke();
	void Frame(UWorld* World, ELevelTick, float Dt);
	void Events(float From, float To);
	void LightEvents(float From, float To);
	void Peak();
	void LightPeak();
	void Burst(int32 Sparks, int32 Embers, float Reach);
	const FDVKStrike* FindLight(float& Now, bool& bUpper) const;
	void EndMove();
	void Shake(float Dt);
	void Draw();
	void Push(int32 Section, FBuf& B);
	void Strip(FBuf& B, const FVector& A, const FVector& Z, float WA, float WZ, const FLinearColor& CA, const FLinearColor& CZ) const;
	void Puff(FBuf& B, const FVector& P, float R, const FLinearColor& C) const;
	UAudioComponent* Sound(const TCHAR* Group, float Volume, bool bAttach, float Pitch = 1.f);
	void Emit(EKind Kind, const FVector& P, const FVector& V, float Life, float Size);

	static constexpr float LineLife = 0.26f;
	ADVKKnight* K;
	const FDVKWeaponFX& Weapon;
	FDelegateHandle Post;
	TObjectPtr<UProceduralMeshComponent> Mesh;
	TObjectPtr<UPointLightComponent> Light;
	TObjectPtr<UMaterialInstanceDynamic> Glow;
	TArray<TObjectPtr<UMaterialInterface>> Mats; // 0 cộng sáng, 1 tối
	TMap<FString, TArray<TObjectPtr<USoundBase>>> Sounds;
	TObjectPtr<UAudioComponent> Rumble;
	TObjectPtr<UAudioComponent> Vu;      // tiếng vù lửa của đòn đang chém
	TObjectPtr<UAudioComponent> FireRun; // lửa chạy dọc lưỡi lúc bật Caps Lock
	TArray<FBit> Bits;
	TArray<FSample> Trail;
	TMap<const FDVKStrike*, FDVKBladePath> Paths;
	const FDVKStrike* Stroke = nullptr; // nét đang vẽ, còn sống sau khi đòn hết
	FTransform StrokeX;
	float StrokeU = 0.f, StrokeAge = 10.f, StrokeTilt = 0.f, StrokeSide = 1.f, StrokeSeed = 0.f;
	bool bSweep = false;
	FVector Origin = FVector::ZeroVector, Eye = FVector::ZeroVector;
	FVector Base = FVector::ZeroVector, Tip = FVector::ZeroVector;
	FVector LineAt = FVector::ZeroVector, LineDir = FVector::ForwardVector;
	float Pos = -1.f, Heat = 0.f, HeatGoal = 0.f, LineAge = 10.f, ShakeLeft = 0.f, Hold = 0.f, Time = 0.f, Floor = 0.f, EmberDebt = 0.f;
	/** Đòn nhẹ đang phát; nullptr: chém mạnh hoặc không đánh. */
	const FDVKStrike* Light1 = nullptr;
	float Power = 1.f, TrailAge = 0.24f, ShakePower = 1.f;
	bool bDrawn = false, bArc = false, bElem = false, bFireOn = false, bPlain = false, bVu = false;
	TUniquePtr<class FDVKElementFX> Elem;
};
