#include "DVKWeaponFX.h"
#include "DVKFireSim.h"

// Kiếm một tay của nữ hiệp sĩ. Mọi số ở đây chủ dự án đã chốt ngày 25-12-2026.
// Số của đòn: vfx/chung/docs/VU_KHI_KIEM.md. Số của lửa: vfx/fire/docs/LUA_TREN_KIEM.md.
namespace
{
	FDVKElementSet KiemLua()
	{
		const auto Nhat = [](int32 Id, EDVKStrikeShape Shape, double Force, double Heat) { FDVKElementStrike S; S.Id = Id; S.Shape = Shape; S.Force = Force; S.Heat = Heat; return S; };
		FDVKElementSet E;
		E.Name = TEXT("Lua");
		E.Make = [](AActor* Owner, UMeshComponent* Weapon) -> TUniquePtr<FDVKElementFX> { return MakeUnique<FDVKFireSim>(Owner, Weapon, FDVKFireLook()); }; // số mặc định của FDVKFireLook là số của kiếm
		E.Strikes = { Nhat(0, EDVKStrikeShape::Path, 0.62, 0.74), Nhat(1, EDVKStrikeShape::Ring, 0.72, 0.84), Nhat(2, EDVKStrikeShape::Path, 0.90, 0.95), Nhat(3, EDVKStrikeShape::Lance, 1.15, 1.12) };
		E.Sounds = { { TEXT("chay"), TEXT("SFX_Lua_Chay_01") }, { TEXT("vu0"), TEXT("SFX_Lua_Vu_01") }, { TEXT("vu1"), TEXT("SFX_Lua_Vu_02") }, { TEXT("vu2"), TEXT("SFX_Lua_Vu_03") }, { TEXT("vu3"), TEXT("SFX_Lua_Vu_04") } };
		return E;
	}

	FDVKWeaponFX Kiem()
	{
		FDVKWeaponFX K;
		K.Name = TEXT("Kiem");
		K.Bone = TEXT("Sword_R");
		K.Root = FVector(0, 0, 0.16); K.Tip = FVector(0, 0, 1);
		K.AnimDir = TEXT("/Game/DVK/V2/Anim");
		const FDVKBeat Chem, Dam{ 3.5f, 0.2f, 0.433f, 1.75f, 4.f, 0.5f }; // cú đâm: nén lâu hơn (0,52 chia hệ số nén 1,20 đã chốt), bật nhanh hơn, ghim lâu hơn
		//  clip                    vệt    vung   đỉnh   hết    lực    khựng   cao độ kết     nhát nhịp
		K.Strikes = {
			{ TEXT("AS_Light1"),    6.4f,  6.4f,  8.0f,  10.2f, 0.45f, 0.035f, 1.28f, false, 0, Chem },
			{ TEXT("AS_Light2"),    8.6f,  8.8f,  10.7f, 13.0f, 0.50f, 0.035f, 1.22f, false, 1, Chem },
			{ TEXT("AS_Light3"),    12.8f, 12.6f, 14.6f, 16.8f, 0.68f, 0.050f, 1.12f, false, 2, Chem },
			{ TEXT("AS_Light4"),    12.4f, 12.8f, 14.4f, 15.6f, 1.08f, 0.150f, 0.94f, true,  3, Dam },
			{ TEXT("AS_SlashMove"), 11.2f, 12.0f, 14.0f, 16.5f, 0.45f, 0.f,    1.28f, false, 0, Chem } }; // chém khi đang đi: nguyên tố và tiếng như đòn 1
		K.Sounds = { { TEXT("gam"), TEXT("SFX_FX_Gam_01") }, { TEXT("xe"), TEXT("SFX_FX_Xe_01") }, { TEXT("xe"), TEXT("SFX_FX_Xe_02") }, { TEXT("xe"), TEXT("SFX_FX_Xe_03") },
			{ TEXT("dap"), TEXT("SFX_FX_Dap_01") }, { TEXT("dap"), TEXT("SFX_FX_Dap_02") }, { TEXT("tan"), TEXT("SFX_FX_Tan_01") }, { TEXT("tan"), TEXT("SFX_FX_Tan_02") } };
		K.Element = KiemLua();
		return K;
	}
}

const FDVKWeaponFX& DVKWeaponFX_Kiem() { static const FDVKWeaponFX W = Kiem(); return W; }
