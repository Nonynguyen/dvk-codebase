#pragma once
#include "CoreMinimal.h"
#include "Engine/DataAsset.h"
#include "DVKKnightSetup.generated.h"

class UStaticMesh;
class USkeletalMesh;
class UAnimSequence;
class UAnimMontage;

/** Một động tác: clip tại chỗ và tốc độ capsule đi kèm, số liệu lấy từ anim_info.json. */
USTRUCT(BlueprintType)
struct FDVKMove
{
	GENERATED_BODY()
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimSequence> Clip;
	/** Tốc độ capsule về phía trước theo khung clip (30 khung/giây), cm/s. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<float> Speed;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float PlayRate = 1.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float BlendIn = 0.1f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float BlendOut = 0.12f;
	/** Giây trong clip; <0: không có. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float LeaveTime = -1.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float LandTime = -1.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float PeakTime = -1.f;
	/** Lúc sớm nhất chuyển sang đòn kế trong chuỗi, giây trong clip; <0: sau đỉnh 0,15 s. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float ChainTime = -1.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float ChainBlend = 0.1f;
	/** Quãng đi của capsule so với lúc bắt đầu: X trước, Y phải, cm, 60 khung/giây. Có thì dùng thay Speed. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<FVector2D> Path;
	/** Lực ở đỉnh đòn: camera giật và rung tay cầm; 0: không có. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float Power = 0.f;
};

USTRUCT(BlueprintType)
struct FDVKAccessory
{
	GENERATED_BODY()
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> Mesh = nullptr;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FName Bone;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FTransform Relative;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") bool bVisible = true;
};

/** Do pipeline/ue_import.py ghi từ socket.json và Accessories/attach.json. */
UCLASS(BlueprintType)
class UDVKKnightSetup : public UDataAsset
{
	GENERATED_BODY()
public:
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<FDVKAccessory> Accessories;
	/** Lúc lưỡi nhanh nhất trong AS_Slash, giây; <0 nếu chưa biết. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float SlashPeakTime = -1.f;

	// Do pipeline/ue_final/b4_nhan_vat.py ghi. Trống thì ADVKKnight dùng tài nguyên mock.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<USkeletalMesh> SkeletalMesh;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> Sword;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> Hair;
	/** Tóc có xương (142 xương như thân). Có thì dùng thay Hair. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<USkeletalMesh> HairSkel;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimSequence> Idle;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimSequence> Walk;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimSequence> Run;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimMontage> SlashMontage;
	/** Chém khi đang đi hoặc chạy; trống thì dùng SlashMontage. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimMontage> SlashMoveMontage;
	/** Tốc độ nhân vật trong game, cm/s; <=0: giữ mặc định của ADVKKnight. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float WalkSpeed = 0.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float RunSpeed = 0.f;
	/** Tốc độ mà clip được làm ra (anim_info.json); <=0: phát clip ở tốc độ gốc. Play rate = tốc độ game / tốc độ clip. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float WalkClipSpeed = 0.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float RunClipSpeed = 0.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FDVKMove SlashHeavy;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FDVKMove Jump;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FDVKMove StopWalk;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FDVKMove SlashMove;
	/** Bộ cầm giáo: 4 hướng né, nghỉ cắm giáo, không ép tay cầm kiếm, không dùng hiệu ứng của kiếm. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") bool bSpear = false;
	/** Né: tới, phải, lui, trái. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<FDVKMove> SpearDash;
	/** Cắm giáo nghỉ: xuống, vòng lặp, nhấc lên. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<TObjectPtr<UAnimSequence>> SpearRest;
	/** Đòn mạnh nối thẳng từ chuỗi thì bỏ phần vào đòn, giây. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float HeavyEntry = 0.f;
	/** Chuỗi đòn chuột trái, theo thứ tự. Trống: chỉ một đòn SlashMontage. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<FDVKMove> Combo;
};
