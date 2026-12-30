#pragma once
#include "CoreMinimal.h"

class UAnimSequence;

/** Quỹ đạo lưỡi của một cú vung, đọc thẳng từ clip rồi làm mượt nên không phụ thuộc tốc độ khung hình. Toạ độ theo lưới nhân vật.
 *  Dùng được cho mọi vũ khí gắn vào một xương: chỉ cần tên xương và hai điểm trên lưỡi. */
struct DVKFXCORE_API FDVKBladePath
{
	TArray<FVector> Base, Tip;
	TArray<float> F, U; // khung trong clip (30/giây); quãng đường 0..1
	float Len = 1.f, Bend = 0.f; // dài, cm; chỗ gãy lớn nhất, độ

	/** Root, End: gốc và mũi lưỡi trong hệ của xương. From, To: khung bắt đầu và hết cú vung. Không đọc được thì trả về rỗng. */
	static FDVKBladePath Read(const UAnimSequence* Clip, FName Bone, const FVector& Root, const FVector& End, float From, float To);
	bool IsValid() const { return U.Num() > 2; }
	/** Quãng đường đã đi ở khung Frame. */
	float At(float Frame) const;
};
