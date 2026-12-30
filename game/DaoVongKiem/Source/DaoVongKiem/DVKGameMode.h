#pragma once
#include "CoreMinimal.h"
#include "GameFramework/GameModeBase.h"
#include "DVKGameMode.generated.h"

UCLASS()
class ADVKGameMode : public AGameModeBase
{
	GENERATED_BODY()
public:
	ADVKGameMode();
	virtual void StartPlay() override;
};
