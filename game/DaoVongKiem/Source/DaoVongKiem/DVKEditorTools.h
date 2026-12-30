#pragma once
#include "CoreMinimal.h"
#include "Kismet/BlueprintFunctionLibrary.h"
#include "DVKEditorTools.generated.h"

class UAnimMontage;
class UAnimSequence;
class USkeleton;

/** Việc mà API Python của editor không làm được; pipeline/ue_import.py gọi. */
UCLASS()
class UDVKEditorTools : public UBlueprintFunctionLibrary
{
	GENERATED_BODY()
public:
	/** Đặt lại montage một đoạn, một section không lặp, đúng độ dài clip hiện tại. */
	UFUNCTION(BlueprintCallable, Category = "DVK")
	static void SyncMontage(UAnimMontage* Montage, UAnimSequence* Sequence);

	/** Đặt Translation Retargeting = Animation cho các xương nêu tên. Trả về số xương đã đặt. */
	UFUNCTION(BlueprintCallable, Category = "DVK")
	static int32 SetTranslationRetargetAnimation(USkeleton* Skeleton, const TArray<FName>& Bones);
};
