#pragma once
#include "CoreMinimal.h"

/** Vẻ ngoài của lửa trên một vũ khí, chọn bằng mockup. Số mặc định là số đã chốt cho kiếm. Biến console dvk.Lua.* từ 0 trở lên thì đè số ở đây, chỉ dùng để thử. */
struct FDVKFireLook
{
	float Thick = 0.33f, Amount = 2.f, Size = 0.85f, Last = 0.5f; // Day, Luong, Co, Lau: nét chém
	float Heat = 1.f, Aura = 0.8f, AuraSize = 0.65f;              // Nung, Aura, CoAura: lúc chém
	float IdleHeat = 0.30f, IdleAura = 0.27f, IdleRate = 0.51f;   // NungNghi, AuraNghi, NhipNghi: lúc không chém
	float Halo = 1.07f, Spread = 2.2f;                            // Quang; LanGiay: số giây cháy từ mũi tới gốc lưỡi khi bật
	float Kick = 2.f;                                             // Rung: giật khung hình ở đòn kết
};
