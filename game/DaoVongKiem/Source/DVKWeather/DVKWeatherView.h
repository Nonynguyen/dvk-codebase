#pragma once
#include "CoreMinimal.h"
#include "SceneViewExtension.h"

/** Số của một khung hình, dựng ở luồng game rồi giao cho luồng vẽ. Ý nghĩa giống vfx/weather/mockup/thoi_tiet.js. */
struct FDVKWeatherFrame
{
	float Rain = 0.f, Wind = 0.f, Wet = 0.f, Puddle = 0.f;
	float Time = 0.f, Gust = 0.f, Drift = 0.f; // giây; quãng gió đẩy hạt mưa, cm; quãng gió đẩy vân nước
	float Indoor = 0.f; // 1: người chơi ở dưới mái nhà
	FVector2f WindDir = FVector2f(0.f, 1.f);
	FVector4f Bolt = FVector4f(0, 0, 0, 0);   // phương vị (rad), hạt giống, độ sáng, mức chớp
	FVector3f TopCenter = FVector3f::ZeroVector; // máy chụp từ trên xuống
	FVector3f Feet = FVector3f::ZeroVector; // chân nhân vật
	float TopWidth = 0.f;                       // cm; 0: chưa có ảnh, coi như trống mái
	FTextureRHIRef Top;
	bool Wets() const { return Wet > 0.003f || Puddle > 0.003f; }
	bool Falls() const { return Rain > 0.005f || Bolt.Z > 0.005f; }
};

/** Hai lượt vẽ: làm ướt GBuffer ngay sau base pass (đèn và Lumen tự phản chiếu đúng), và mưa, nước bắn, tia chớp sau tonemap. Không có gì để vẽ thì không thêm lượt nào. */
class DVKWEATHER_API FDVKWeatherView : public FWorldSceneViewExtension
{
public:
	FDVKWeatherView(const FAutoRegister& Reg, UWorld* World) : FWorldSceneViewExtension(Reg, World) {}
	/** Gọi ở luồng game mỗi khung. */
	void Push(const FDVKWeatherFrame& Frame, class FTextureResource* Top);
	float Dim = 0.f; // bậc phơi sáng cộng thêm; luồng game
	float Indoor = 0.f;
	float Cloud = 0.f; // mức âm u; luồng game
	virtual void SetupView(FSceneViewFamily& Family, FSceneView& View) override;
	virtual void PostRenderBasePassDeferred_RenderThread(FRDGBuilder& GraphBuilder, FSceneView& View, const FRenderTargetBindingSlots& Targets, TRDGUniformBufferRef<FSceneTextureUniformParameters> SceneTextures) override;
	virtual void SubscribeToPostProcessingPass(EPostProcessingPass Pass, const FSceneView& View, FPostProcessingPassDelegateArray& Out, bool bEnabled) override;

private:
	FScreenPassTexture Draw(FRDGBuilder& GraphBuilder, const FSceneView& View, const FPostProcessMaterialInputs& Inputs);
	FDVKWeatherFrame Now; // chỉ luồng vẽ dùng
};
