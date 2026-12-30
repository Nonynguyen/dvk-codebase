#pragma once
#include "CoreMinimal.h"
#include "GameFramework/SpringArmComponent.h"
#include "DVKSpringArm.generated.h"

// Cần máy: gặp vật cản thì co ngay để không xuyên, hết vật cản thì dãn dần thay vì bật ra trong một khung.
UCLASS()
class UDVKSpringArm : public USpringArmComponent
{
	GENERATED_BODY()
public:
	UPROPERTY(EditAnywhere) float ReturnSpeed = 4.f;
protected:
	virtual FVector BlendLocations(const FVector& Desired, const FVector& Hit, bool bHit, float DeltaTime) override
	{
		const FVector Origin = GetComponentLocation() + TargetOffset;
		const double Full = FVector::Dist(Desired, Origin);
		const float Free = bHit && Full > 1.0 ? (float)FMath::Clamp(FVector::Dist(Hit, Origin) / Full, 0.0, 1.0) : 1.f;
		Ratio = Ratio < 0.f || Free < Ratio ? Free : FMath::FInterpTo(Ratio, Free, DeltaTime, ReturnSpeed);
		return Origin + (Desired - Origin) * Ratio;
	}
private:
	float Ratio = -1.f;
};
