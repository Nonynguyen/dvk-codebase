#pragma once
#include "CoreMinimal.h"
#include "SceneViewExtension.h"

class UTexture;

/** Một đỉnh của tấm lửa. P: điểm ảnh ảo, khung cao 720, gốc trên trái. A, B: như trang mockup. Depth: độ sâu tính từ camera, cm. */
struct FDVKFireVert
{
	FVector4f A, B;
	FVector2f P;
	float Depth;
	float Back; // 1: nằm sau người, bị thân người che; cộng 2: lửa quanh kiếm (tô màu riêng)
};
static_assert(sizeof(FDVKFireVert) == 48, "phai khop voi DVKFire.usf");

/** Dữ liệu một khung hình, dựng ở luồng game rồi giao cho luồng vẽ. */
struct FDVKFireFrame
{
	struct FDraw { int32 First = 0, Num = 0; UTexture* Tex = nullptr; }; // Tex rỗng: tàn lửa tròn
	TArray<FDVKFireVert> Verts;
	TArray<FDraw> Draws;
	FVector2f Size = FVector2f(1280.f, 720.f);
	FVector4f Blade = FVector4f(0, 0, 1, 1); // gốc và mũi lưỡi, điểm ảnh ảo
	float BladePx = 1.f;                     // điểm ảnh ảo trên một cm ở lưỡi kiếm
	FVector4f Burn = FVector4f(0, 2, 0, 0);   // nung khi bật Caps Lock: độ nung, vị trí đường cháy (1 mũi, 0 gốc), độ sáng đường cháy, giờ chảy của vân
	float Halo = 1.f;                        // quầng sáng quanh lưỡi
	float Heat = 0.f, Time = 0.f, Dim = 0.f;
	float Zoom = 1.f;                        // giật máy quay lúc trúng
	FVector2f Shift = FVector2f::ZeroVector; // tỉ lệ khung hình
	bool IsEmpty() const { return Verts.Num() == 0 && Heat < 0.01f && Burn.X < 0.005f && Zoom <= 1.f; }
};

DECLARE_DELEGATE_RetVal_TwoParams(bool, FDVKFireBuild, const FSceneView&, FDVKFireFrame&);

/** Vẽ lửa sau bước tonemap: gom nhiệt vào một bộ đệm (lấy lớn nhất), tô bằng dải màu, trộn lên hình. Công thức lấy nguyên từ kit/reports/FX_HEAVY/mockup_lua/index.html. */
class DVKFIRE_API FDVKFireView : public FWorldSceneViewExtension
{
public:
	FDVKFireView(const FAutoRegister& Reg, UWorld* World);
	/** Gọi ở luồng game với đúng góc nhìn của khung sắp vẽ. */
	FDVKFireBuild Build;
	virtual void SetupView(FSceneViewFamily& Family, FSceneView& View) override;
	virtual void SubscribeToPostProcessingPass(EPostProcessingPass Pass, const FSceneView& View, FPostProcessingPassDelegateArray& Out, bool bEnabled) override;

private:
	FScreenPassTexture Draw(FRDGBuilder& GraphBuilder, const FSceneView& View, const FPostProcessMaterialInputs& Inputs);
	struct FRender { FDVKFireFrame F; TArray<FTextureRHIRef> Tex; };
	TSharedPtr<FRender, ESPMode::ThreadSafe> Now; // chỉ luồng vẽ dùng
};
