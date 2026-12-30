#include "DVKWeatherView.h"
#include "DataDrivenShaderPlatformInfo.h"
#include "FXRenderingUtils.h"
#include "GlobalShader.h"
#include "Misc/Paths.h"
#include "Modules/ModuleManager.h"
#include "PipelineStateCache.h"
#include "PostProcess/PostProcessMaterialInputs.h"
#include "RenderGraphUtils.h"
#include "SceneTexturesConfig.h"
#include "ScreenPass.h"
#include "ShaderCore.h"
#include "ShaderParameterStruct.h"
#include "SystemTextures.h"
#include "TextureResource.h"

class FDVKWeatherModule : public IModuleInterface
{
public:
	virtual void StartupModule() override
	{
		// Thư mục Shaders đã được DVKFire khai là /DVKFire; mỗi đường dẫn ảo chỉ khai một lần nên ở đây dùng tên riêng.
		const FString Dir = FPaths::ConvertRelativePathToFull(FPaths::Combine(FPaths::ProjectDir(), TEXT("Shaders")));
		if (FPaths::DirectoryExists(Dir)) { AddShaderSourceDirectoryMapping(TEXT("/DVKWeather"), Dir); }
	}
};
IMPLEMENT_MODULE(FDVKWeatherModule, DVKWeather)

BEGIN_SHADER_PARAMETER_STRUCT(FDVKWeatherScene, )
	SHADER_PARAMETER_RDG_TEXTURE(Texture2D, SceneDepth)
	SHADER_PARAMETER_RDG_TEXTURE(Texture2D, TopDepth)
	SHADER_PARAMETER(FVector4f, ViewRect)
	SHADER_PARAMETER(FVector4f, DepthConv)
	SHADER_PARAMETER(FVector3f, CamPos)
	SHADER_PARAMETER(FVector3f, CamF)
	SHADER_PARAMETER(FVector3f, CamR)
	SHADER_PARAMETER(FVector3f, CamU)
	SHADER_PARAMETER(FVector2f, TanF)
	SHADER_PARAMETER(FVector2f, WindDir)
	SHADER_PARAMETER(FVector4f, Fall)   // mưa, gió, ướt, vũng
	SHADER_PARAMETER(FVector4f, Clock)  // giây, quãng gió đẩy mưa, quãng gió đẩy vân, trong nhà
	SHADER_PARAMETER(FVector4f, Top)    // tâm x, y, cao độ máy, bề rộng
	SHADER_PARAMETER(FVector4f, Bolt)
	SHADER_PARAMETER(FVector4f, Feet)
	SHADER_PARAMETER(FVector2f, OutMin)
	SHADER_PARAMETER(FVector2f, OutSize)
END_SHADER_PARAMETER_STRUCT()

class FDVKWetPS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKWetPS);
	SHADER_USE_PARAMETER_STRUCT(FDVKWetPS, FGlobalShader);
	BEGIN_SHADER_PARAMETER_STRUCT(FParameters, )
		SHADER_PARAMETER_STRUCT_INCLUDE(FDVKWeatherScene, S)
		SHADER_PARAMETER_RDG_TEXTURE(Texture2D, InA)
		SHADER_PARAMETER_RDG_TEXTURE(Texture2D, InB)
		SHADER_PARAMETER_RDG_TEXTURE(Texture2D, InC)
		RENDER_TARGET_BINDING_SLOTS()
	END_SHADER_PARAMETER_STRUCT()
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKWetPS, "/DVKWeather/DVKWeather.usf", "WetPS", SF_Pixel);

class FDVKAirPS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKAirPS);
	SHADER_USE_PARAMETER_STRUCT(FDVKAirPS, FGlobalShader);
	BEGIN_SHADER_PARAMETER_STRUCT(FParameters, )
		SHADER_PARAMETER_STRUCT_INCLUDE(FDVKWeatherScene, S)
		SHADER_PARAMETER_RDG_TEXTURE(Texture2D, Color)
		SHADER_PARAMETER_SAMPLER(SamplerState, Lin)
		SHADER_PARAMETER(FVector4f, ColorRect)
		RENDER_TARGET_BINDING_SLOTS()
	END_SHADER_PARAMETER_STRUCT()
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKAirPS, "/DVKWeather/DVKWeather.usf", "AirPS", SF_Pixel);

BEGIN_SHADER_PARAMETER_STRUCT(FDVKDropParameters, )
	SHADER_PARAMETER_STRUCT_INCLUDE(FDVKWeatherScene, S)
	SHADER_PARAMETER_RDG_TEXTURE(Texture2D, Color)
	SHADER_PARAMETER_SAMPLER(SamplerState, Lin)
	SHADER_PARAMETER(FVector4f, ColorRect)
	SHADER_PARAMETER(float, Splash)
	RENDER_TARGET_BINDING_SLOTS()
END_SHADER_PARAMETER_STRUCT()

class FDVKDropVS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKDropVS);
	SHADER_USE_PARAMETER_STRUCT(FDVKDropVS, FGlobalShader);
	using FParameters = FDVKDropParameters;
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKDropVS, "/DVKWeather/DVKWeather.usf", "DropVS", SF_Vertex);

class FDVKDropPS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKDropPS);
	SHADER_USE_PARAMETER_STRUCT(FDVKDropPS, FGlobalShader);
	using FParameters = FDVKDropParameters;
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKDropPS, "/DVKWeather/DVKWeather.usf", "DropPS", SF_Pixel);

namespace
{
	FDVKWeatherScene MakeScene(FRDGBuilder& GraphBuilder, const FSceneView& View, FRDGTextureRef Depth, const FDVKWeatherFrame& F)
	{
		const FIntRect Raw = UE::FXRenderingUtils::GetRawViewRectUnsafe(View);
		const FMatrix W = View.ViewMatrices.GetWorldToView(), P = View.ViewMatrices.GetViewToClipNoAA();
		FDVKWeatherScene S;
		S.SceneDepth = Depth;
		S.TopDepth = F.Top.IsValid() ? RegisterExternalTexture(GraphBuilder, F.Top, TEXT("DVKWeather.Top")) : GSystemTextures.GetBlackDummy(GraphBuilder);
		S.ViewRect = FVector4f(Raw.Min.X, Raw.Min.Y, Raw.Width(), Raw.Height());
		S.DepthConv = View.InvDeviceZToWorldZTransform;
		S.CamPos = FVector3f(View.ViewMatrices.GetViewOrigin());
		S.CamR = FVector3f(W.GetColumn(0)); S.CamU = FVector3f(W.GetColumn(1)); S.CamF = FVector3f(W.GetColumn(2));
		S.TanF = FVector2f(1.0 / P.M[0][0], 1.0 / P.M[1][1]);
		S.WindDir = F.WindDir;
		S.Fall = FVector4f(F.Rain, F.Wind, F.Wet, F.Puddle);
		S.Clock = FVector4f(F.Time, F.Gust, F.Drift, F.Indoor);
		S.Top = FVector4f(F.TopCenter.X, F.TopCenter.Y, F.TopCenter.Z, F.Top.IsValid() ? F.TopWidth : 0.f);
		S.Bolt = F.Bolt;
		S.Feet = FVector4f(F.Feet, 0.f);
		S.OutMin = FVector2f(Raw.Min); S.OutSize = FVector2f(Raw.Size());
		return S;
	}
}

void FDVKWeatherView::Push(const FDVKWeatherFrame& Frame, FTextureResource* Top)
{
	TWeakPtr<FSceneViewExtensionBase, ESPMode::ThreadSafe> Weak = AsWeak();
	ENQUEUE_RENDER_COMMAND(DVKWeatherFrame)([Weak, Frame, Top](FRHICommandListImmediate&)
	{
		if (const TSharedPtr<FSceneViewExtensionBase, ESPMode::ThreadSafe> Me = Weak.Pin())
		{
			FDVKWeatherFrame& N = static_cast<FDVKWeatherView*>(Me.Get())->Now;
			N = Frame;
			N.Top = Top ? Top->TextureRHI : nullptr;
		}
	});
}

void FDVKWeatherView::SetupView(FSceneViewFamily&, FSceneView& View)
{
	// Sau khi các vùng hậu kỳ đã trộn xong, nên trong nhà vẫn giữ phơi sáng riêng của nó.
	if (View.bIsSceneCapture || (Dim == 0.f && Cloud == 0.f)) { return; }
	FFinalPostProcessSettings& P = View.FinalPostProcessSettings;
	P.AutoExposureBias += Dim;
	// Trời âm u không còn vệt nắng lọt tán: cho ánh trời lọt vào chỗ khuất, và cho mắt mở thêm (vùng rừng chặn mức tối theo lúc có nắng).
	P.LumenSkylightLeaking = FMath::Max(P.LumenSkylightLeaking, 0.12f * Cloud * (1.f - 0.75f * Indoor));
	P.AutoExposureMinBrightness *= FMath::Lerp(1.f, 0.35f, Cloud * (1.f - Indoor));
}

void FDVKWeatherView::PostRenderBasePassDeferred_RenderThread(FRDGBuilder& GraphBuilder, FSceneView& View, const FRenderTargetBindingSlots& Targets, TRDGUniformBufferRef<FSceneTextureUniformParameters>)
{
	if (!Now.Wets() || View.bIsSceneCapture || View.bIsReflectionCapture || View.bIsPlanarReflection) { return; }
	const FRDGTextureRef A = Targets[1].GetTexture(), B = Targets[2].GetTexture(), C = Targets[3].GetTexture(), Depth = Targets.DepthStencil.GetTexture();
	if (!A || !B || !C || !Depth || Depth->Desc.IsMultisample()) { return; }
	RDG_EVENT_SCOPE(GraphBuilder, "DVKWeather.Wet");
	auto Copy = [&GraphBuilder](FRDGTextureRef T, const TCHAR* Name)
	{
		const FRDGTextureDesc D = FRDGTextureDesc::Create2D(T->Desc.Extent, T->Desc.Format, FClearValueBinding::None, TexCreate_ShaderResource | (T->Desc.Flags & TexCreate_SRGB));
		const FRDGTextureRef R = GraphBuilder.CreateTexture(D, Name);
		AddCopyTexturePass(GraphBuilder, T, R, FRHICopyTextureInfo());
		return R;
	};
	auto* P = GraphBuilder.AllocParameters<FDVKWetPS::FParameters>();
	P->S = MakeScene(GraphBuilder, View, Depth, Now);
	P->InA = Copy(A, TEXT("DVKWeather.A")); P->InB = Copy(B, TEXT("DVKWeather.B")); P->InC = Copy(C, TEXT("DVKWeather.C"));
	P->RenderTargets[0] = FRenderTargetBinding(A, ERenderTargetLoadAction::ELoad);
	P->RenderTargets[1] = FRenderTargetBinding(B, ERenderTargetLoadAction::ELoad);
	P->RenderTargets[2] = FRenderTargetBinding(C, ERenderTargetLoadAction::ELoad);
	const FScreenPassTextureViewport VP(A, UE::FXRenderingUtils::GetRawViewRectUnsafe(View));
	AddDrawScreenPass(GraphBuilder, RDG_EVENT_NAME("GBuffer"), View, VP, VP, TShaderMapRef<FDVKWetPS>(GetGlobalShaderMap(View.GetFeatureLevel())), P);
}

void FDVKWeatherView::SubscribeToPostProcessingPass(EPostProcessingPass Pass, const FSceneView& View, FPostProcessingPassDelegateArray& Out, bool)
{
	if (Pass == EPostProcessingPass::Tonemap && Now.Falls() && !View.bIsSceneCapture) { Out.Add(FPostProcessingPassDelegate::CreateRaw(this, &FDVKWeatherView::Draw)); }
}

FScreenPassTexture FDVKWeatherView::Draw(FRDGBuilder& GraphBuilder, const FSceneView& View, const FPostProcessMaterialInputs& Inputs)
{
	if (!Now.Falls() || !Inputs.SceneTextures.SceneTextures) { return Inputs.ReturnUntouchedSceneColorForPostProcessing(GraphBuilder); }
	RDG_EVENT_SCOPE(GraphBuilder, "DVKWeather.Rain");
	const FScreenPassTexture Color = FScreenPassTexture::CopyFromSlice(GraphBuilder, Inputs.GetInput(EPostProcessMaterialInput::SceneColor));
	FScreenPassRenderTarget Output = Inputs.OverrideOutput;
	if (!Output.IsValid()) { Output = FScreenPassRenderTarget::CreateFromInput(GraphBuilder, Color, View.GetOverwriteLoadAction(), TEXT("DVKWeather.Output")); }
	FDVKWeatherScene S = MakeScene(GraphBuilder, View, Inputs.SceneTextures.SceneTextures->GetContents()->SceneDepthTexture, Now);
	S.OutMin = FVector2f(Output.ViewRect.Min); S.OutSize = FVector2f(Output.ViewRect.Size());
	const FVector2f CE(Color.Texture->Desc.Extent);
	const FVector4f CR(Color.ViewRect.Min.X / CE.X, Color.ViewRect.Min.Y / CE.Y, Color.ViewRect.Width() / CE.X, Color.ViewRect.Height() / CE.Y);
	FRHISamplerState* Lin = TStaticSamplerState<SF_Bilinear, AM_Clamp, AM_Clamp, AM_Clamp>::GetRHI();
	const FGlobalShaderMap* Map = GetGlobalShaderMap(View.GetFeatureLevel());
	{
		auto* P = GraphBuilder.AllocParameters<FDVKAirPS::FParameters>();
		P->S = S; P->Color = Color.Texture; P->Lin = Lin; P->ColorRect = CR;
		P->RenderTargets[0] = Output.GetRenderTargetBinding();
		AddDrawScreenPass(GraphBuilder, RDG_EVENT_NAME("Air"), View, FScreenPassTextureViewport(Output), FScreenPassTextureViewport(Color), TShaderMapRef<FDVKAirPS>(Map), P);
	}
	const TShaderMapRef<FDVKDropVS> VS(Map);
	const TShaderMapRef<FDVKDropPS> PS(Map);
	for (int32 I = 0; I < 2; ++I)
	{
		const int32 Num = FMath::RoundToInt((I == 0 ? 8000.f : 26000.f) * Now.Rain);
		if (Num < 1) { continue; }
		auto* P = GraphBuilder.AllocParameters<FDVKDropParameters>();
		P->S = S; P->Color = Color.Texture; P->Lin = Lin; P->ColorRect = CR; P->Splash = I == 0 ? 1.f : 0.f;
		P->RenderTargets[0] = FRenderTargetBinding(Output.Texture, ERenderTargetLoadAction::ELoad);
		const FIntRect R = Output.ViewRect;
		GraphBuilder.AddPass(RDG_EVENT_NAME("%s %d", I == 0 ? TEXT("Splashes") : TEXT("Drops"), Num), P, ERDGPassFlags::Raster, [P, VS, PS, Num, R](FRHICommandList& Cmd)
		{
			Cmd.SetViewport(R.Min.X, R.Min.Y, 0.f, R.Max.X, R.Max.Y, 1.f);
			FGraphicsPipelineStateInitializer G;
			Cmd.ApplyCachedRenderTargets(G);
			G.BlendState = TStaticBlendState<CW_RGB, BO_Add, BF_One, BF_InverseSourceAlpha>::GetRHI();
			G.RasterizerState = TStaticRasterizerState<FM_Solid, CM_None>::GetRHI();
			G.DepthStencilState = TStaticDepthStencilState<false, CF_Always>::GetRHI();
			G.BoundShaderState.VertexDeclarationRHI = GEmptyVertexDeclaration.VertexDeclarationRHI;
			G.BoundShaderState.VertexShaderRHI = VS.GetVertexShader();
			G.BoundShaderState.PixelShaderRHI = PS.GetPixelShader();
			G.PrimitiveType = PT_TriangleStrip;
			SetGraphicsPipelineState(Cmd, G, 0);
			SetShaderParameters(Cmd, VS, VS.GetVertexShader(), *P);
			SetShaderParameters(Cmd, PS, PS.GetPixelShader(), *P);
			Cmd.DrawPrimitive(0, 2, Num);
		});
	}
	return MoveTemp(Output);
}
