#pragma once
#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "DVKMiniMap.generated.h"

/** Mini map góc trên phải, xoay theo camera. Phím M: nhỏ, cả đảo, tắt. Không hiện khi chạy máy thử (-DVKTest). Ảnh: pipeline/lang/ban_do.py. */
UCLASS()
class UDVKMiniMap : public UWorldSubsystem
{
	GENERATED_BODY()
public:
	virtual void OnWorldBeginPlay(UWorld& World) override;
	virtual void Deinitialize() override;
	virtual bool DoesSupportWorldType(const EWorldType::Type Type) const override { return Type == EWorldType::Game || Type == EWorldType::PIE; }

private:
	UPROPERTY() TObjectPtr<class UTexture2D> Map;
	TSharedPtr<class SDVKMiniMap> Widget;
};
