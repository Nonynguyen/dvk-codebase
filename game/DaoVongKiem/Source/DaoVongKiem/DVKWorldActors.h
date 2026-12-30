#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "DVKWorldActors.generated.h"

class UHierarchicalInstancedStaticMeshComponent;
class UBoxComponent;

/** Một loại mesh rải nhiều bản (cây, cỏ, đá, gươm giáo). Dữ liệu instance lưu trong map. */
UCLASS()
class ADVKInstances : public AActor
{
	GENERATED_BODY()
public:
	ADVKInstances();
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "DVK")
	TObjectPtr<UHierarchicalInstancedStaticMeshComponent> Instances;
};

/** Tường vô hình: chặn người chơi, không chặn camera. */
UCLASS()
class ADVKInvisibleWall : public AActor
{
	GENERATED_BODY()
public:
	ADVKInvisibleWall();
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "DVK")
	TObjectPtr<UBoxComponent> Box;
};
