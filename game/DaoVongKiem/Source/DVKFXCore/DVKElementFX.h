#pragma once
#include "CoreMinimal.h"

/** Hình của một nhát có nguyên tố. */
enum class EDVKStrikeShape : uint8
{
	Path, // bám đúng đường mũi vũ khí: chém, quét
	Ring, // vòng tròn quanh người: đòn xoay
	Lance // ngọn thẳng phóng theo lưỡi: đâm
};

/** Một nhát, nhìn từ phía nguyên tố. */
struct FDVKElementStrike
{
	int32 Id = 0; // đòn khác nhau thì khác Id; cũng là số của nhóm tiếng "vu<Id>"
	EDVKStrikeShape Shape = EDVKStrikeShape::Path;
	double Force = 0.62, Heat = 0.74; // độ mạnh của hiệu ứng, độ sáng của lưỡi (lửa: độ nung)
	// Ring: bán kính, góc quét (độ), cao hơn tâm người, độ nghiêng, bề dày. cm.
	double Radius = 162.0, Arc = 352.0, Up = 26.0, Tilt = 12.0, Thick = 80.0;
	// Lance: lùi sau gốc lưỡi, chiều dài, nửa bề rộng. cm.
	double Back = 6.0, Length = 720.0, Half = 17.0;
};

/** Một nguyên tố đang bám trên vũ khí: lửa bây giờ, băng hay sét sau này. Nhân vật chỉ gọi qua lớp này nên thêm nguyên tố không phải sửa code đánh đấm.
 *  Hướng dẫn: vfx/chung/docs/THEM_NGUYEN_TO.md. */
class FDVKElementFX
{
public:
	virtual ~FDVKElementFX() = default;
	virtual bool IsReady() const = 0;
	/** Mỗi khung: gốc và mũi lưỡi thật. */
	virtual void Tick(float Dt, const FVector& Base, const FVector& Tip) = 0;
	/** Còn Left giây nữa thì lưỡi bắt đầu quét. Gọi lại mỗi khung cũng được. */
	virtual void Warm(const FDVKElementStrike& D, float Left) = 0;
	/** Đường lưỡi trong không gian game: từng điểm U (0..1), gốc, mũi. Gọi mỗi khung trong lúc quét. */
	struct FPoint { float U; FVector B, T; };
	virtual void Sweep(const FDVKElementStrike& D, bool bNew, float U, TArray<FPoint>&& Path) = 0;
	/** Đòn dừng giữa chừng. */
	virtual void Cancel() = 0;
	/** Bật hoặc tắt hiệu ứng nhẹ bám liên tục trên lưỡi. */
	virtual void SetIdle(bool bOn) = 0;
	/** Đòn kết trúng: giật khung hình. */
	virtual void Kick() = 0;
	/** Số giây hiệu ứng lan từ mũi tới gốc lưỡi khi bật; tiếng bật kéo theo số này. */
	virtual float SpreadTime() const = 0;
};
