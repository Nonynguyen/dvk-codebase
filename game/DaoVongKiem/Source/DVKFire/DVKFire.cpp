#include "DVKFire.h"
#include "DataDrivenShaderPlatformInfo.h"
#include "Engine/Texture.h"
#include "FXRenderingUtils.h"
#include "GenerateMips.h"
#include "GlobalShader.h"
#include "Misc/Paths.h"
#include "Modules/ModuleManager.h"
#include "PipelineStateCache.h"
#include "PostProcess/PostProcessMaterialInputs.h"
#include "RenderGraphUtils.h"
#include "ScreenPass.h"
#include "SceneTexturesConfig.h"
#include "ShaderCore.h"
#include "ShaderParameterStruct.h"
#include "TextureResource.h"

class FDVKFireModule : public IModuleInterface
{
public:
	virtual void StartupModule() override
	{
		const FString Dir = FPaths::ConvertRelativePathToFull(FPaths::Combine(FPaths::ProjectDir(), TEXT("Shaders")));
		if (FPaths::DirectoryExists(Dir)) { AddShaderSourceDirectoryMapping(TEXT("/DVKFire"), Dir); }
	}
};
IMPLEMENT_MODULE(FDVKFireModule, DVKFire)

BEGIN_SHADER_PARAMETER_STRUCT(FDVKFireScene, )
	SHADER_PARAMETER_RDG_TEXTURE(Texture2D, SceneDepth)
	SHADER_PARAMETER_RDG_TEXTURE(Texture2D, BodyDepth)
	SHADER_PARAMETER_RDG_TEXTURE_SRV(Texture2D<uint2>, BodyStencil)
	SHADER_PARAMETER(FVector4f, ViewRect)  // góc trên trái và cỡ khung nhìn trong ảnh độ sâu
	SHADER_PARAMETER(FVector4f, BodyRect)
	SHADER_PARAMETER(FVector4f, DepthConv)
	SHADER_PARAMETER(FVector2f, OutMin)
	SHADER_PARAMETER(FVector2f, OutSize)
	SHADER_PARAMETER(FVector2f, Size)
	SHADER_PARAMETER_SAMPLER(SamplerState, Lin)
END_SHADER_PARAMETER_STRUCT()

class FDVKSpriteVS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKSpriteVS);
	SHADER_USE_PARAMETER_STRUCT(FDVKSpriteVS, FGlobalShader);
	BEGIN_SHADER_PARAMETER_STRUCT(FParameters, )
		SHADER_PARAMETER_RDG_BUFFER_SRV(StructuredBuffer<FVert>, Verts)
		SHADER_PARAMETER(FVector2f, VSize)
		SHADER_PARAMETER(uint32, First)
	END_SHADER_PARAMETER_STRUCT()
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKSpriteVS, "/DVKFire/DVKFire.usf", "SpriteVS", SF_Vertex);

class FDVKSpritePS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKSpritePS);
	SHADER_USE_PARAMETER_STRUCT(FDVKSpritePS, FGlobalShader);
	BEGIN_SHADER_PARAMETER_STRUCT(FParameters, )
		SHADER_PARAMETER_STRUCT_INCLUDE(FDVKFireScene, S)
		SHADER_PARAMETER_TEXTURE(Texture2D, Atlas)
		SHADER_PARAMETER(float, Dot)
	END_SHADER_PARAMETER_STRUCT()
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKSpritePS, "/DVKFire/DVKFire.usf", "SpritePS", SF_Pixel);

BEGIN_SHADER_PARAMETER_STRUCT(FDVKSpritePass, )
	SHADER_PARAMETER_STRUCT_INCLUDE(FDVKSpriteVS::FParameters, VS)
	SHADER_PARAMETER_STRUCT_INCLUDE(FDVKSpritePS::FParameters, PS)
	RENDER_TARGET_BINDING_SLOTS()
END_SHADER_PARAMETER_STRUCT()

class FDVKBladePS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKBladePS);
	SHADER_USE_PARAMETER_STRUCT(FDVKBladePS, FGlobalShader);
	BEGIN_SHADER_PARAMETER_STRUCT(FParameters, )
		SHADER_PARAMETER_STRUCT_INCLUDE(FDVKFireScene, S)
		SHADER_PARAMETER(FVector4f, Blade)
		RENDER_TARGET_BINDING_SLOTS()
	END_SHADER_PARAMETER_STRUCT()
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKBladePS, "/DVKFire/DVKFire.usf", "BladePS", SF_Pixel);

class FDVKComposePS : public FGlobalShader
{
public:
	DECLARE_GLOBAL_SHADER(FDVKComposePS);
	SHADER_USE_PARAMETER_STRUCT(FDVKComposePS, FGlobalShader);
	BEGIN_SHADER_PARAMETER_STRUCT(FParameters, )
		SHADER_PARAMETER_STRUCT_INCLUDE(FDVKFireScene, S)
		SHADER_PARAMETER_RDG_TEXTURE(Texture2D, Color)
		SHADER_PARAMETER(FVector4f, ColorRect)
		SHADER_PARAMETER_RDG_TEXTURE(Texture2D, HeatTex)
		SHADER_PARAMETER_RDG_TEXTURE(Texture2D, BladeTex)
		SHADER_PARAMETER(FVector4f, Blade)
		SHADER_PARAMETER(FVector4f, Knobs) // điểm ảnh trên cm, độ nung, giây, độ tối nền
		SHADER_PARAMETER(FVector4f, Burn)
		SHADER_PARAMETER(FVector4f, Kick)  // phóng, dời x, dời y
		RENDER_TARGET_BINDING_SLOTS()
	END_SHADER_PARAMETER_STRUCT()
	static bool ShouldCompilePermutation(const FGlobalShaderPermutationParameters& P) { return IsFeatureLevelSupported(P.Platform, ERHIFeatureLevel::SM5); }
};
IMPLEMENT_GLOBAL_SHADER(FDVKComposePS, "/DVKFire/DVKFire.usf", "ComposePS", SF_Pixel);

FDVKFireView::FDVKFireView(const FAutoRegister& Reg, UWorld* World) : FWorldSceneViewExtension(Reg, World) {}

void FDVKFireView::SetupView(FSceneViewFamily& Family, FSceneView& View)
{
	TSharedPtr<FRender, ESPMode::ThreadSafe> R;
	FDVKFireFrame F;
	if (Build.IsBound() && Build.Execute(View, F) && !F.IsEmpty())
	{
		R = MakeShared<FRender, ESPMode::ThreadSafe>();
		R->F = MoveTemp(F);
	}
	TArray<FTextureResource*> Res;
	if (R) { for (const FDVKFireFrame::FDraw& D : R->F.Draws) { Res.Add(D.Tex ? D.Tex->GetResource() : nullptr); } }
	TWeakPtr<FSceneViewExtensionBase, ESPMode::ThreadSafe> Weak = AsWeak();
	ENQUEUE_RENDER_COMMAND(DVKFireFrame)([Weak, R, Res = MoveTemp(Res)](FRHICommandListImmediate&)
	{
		if (const TSharedPtr<FSceneViewExtensionBase, ESPMode::ThreadSafe> Me = Weak.Pin())
		{
			if (R) { for (FTextureResource* T : Res) { R->Tex.Add(T ? T->TextureRHI : nullptr); } }
			static_cast<FDVKFireView*>(Me.Get())->Now = R;
		}
	});
}

void FDVKFireView::SubscribeToPostProcessingPass(EPostProcessingPass Pass, const FSceneView& View, FPostProcessingPassDelegateArray& Out, bool bEnabled)
{
	if (Pass == EPostProcessingPass::Tonemap && Now) { Out.Add(FPostProcessingPassDelegate::CreateRaw(this, &FDVKFireView::Draw)); }
}

FScreenPassTexture FDVKFireView::Draw(FRDGBuilder& GraphBuilder, const FSceneView& View, const FPostProcessMaterialInputs& Inputs)
{
	const TSharedPtr<FRender, ESPMode::ThreadSafe> R = Now;
	if (!R || !Inputs.SceneTextures.SceneTextures) { return Inputs.ReturnUntouchedSceneColorForPostProcessing(GraphBuilder); }
	RDG_EVENT_SCOPE(GraphBuilder, "DVKFire");
	const FDVKFireFrame& F = R->F;
	const FScreenPassTexture Color = FScreenPassTexture::CopyFromSlice(GraphBuilder, Inputs.GetInput(EPostProcessMaterialInput::SceneColor));
	FScreenPassRenderTarget Output = Inputs.OverrideOutput;
	if (!Output.IsValid()) { Output = FScreenPassRenderTarget::CreateFromInput(GraphBuilder, Color, View.GetOverwriteLoadAction(), TEXT("DVKFire.Output")); }

	const FSceneTextureUniformParameters& ST = *Inputs.SceneTextures.SceneTextures->GetContents();
	const FIntRect Raw = UE::FXRenderingUtils::GetRawViewRectUnsafe(View);
	FDVKFireScene S;
	S.SceneDepth = ST.SceneDepthTexture; S.BodyDepth = ST.CustomDepthTexture; S.BodyStencil = ST.CustomStencilTexture;
	S.ViewRect = FVector4f(Raw.Min.X, Raw.Min.Y, Raw.Width(), Raw.Height());
	// Chưa bật custom depth thì engine đưa ảnh giả 1x1: đọc điểm (0,0), stencil 0, tức không có người và kiếm.
	S.BodyRect = ST.CustomDepthTexture->Desc.Extent == ST.SceneDepthTexture->Desc.Extent ? S.ViewRect : FVector4f(0, 0, 0, 0);
	S.DepthConv = View.InvDeviceZToWorldZTransform;
	S.Size = F.Size;
	S.Lin = TStaticSamplerState<SF_Trilinear, AM_Clamp, AM_Clamp, AM_Clamp>::GetRHI();

	const FGlobalShaderMap* Map = GetGlobalShaderMap(View.GetFeatureLevel());
	const ETextureCreateFlags Flags = TexCreate_RenderTargetable | TexCreate_ShaderResource | TexCreate_UAV;
	const auto Full = [](FIntPoint E) { return FScreenPassTextureViewport(E, FIntRect(FIntPoint::ZeroValue, E)); };

	// 1. Mặt nạ lưỡi kiếm.
	const FIntPoint BE(FMath::Max(64, FMath::RoundToInt(F.Size.X * 0.75f)), 540), HE(FMath::Max(64, FMath::RoundToInt(F.Size.X)), 720);
	FRDGTextureRef BladeTex = GraphBuilder.CreateTexture(FRDGTextureDesc::Create2D(BE, PF_R16F, FClearValueBinding::Black, Flags, 9), TEXT("DVKFire.Blade"));
	{
		auto* P = GraphBuilder.AllocParameters<FDVKBladePS::FParameters>();
		P->S = S; P->S.OutMin = FVector2f::ZeroVector; P->S.OutSize = FVector2f(BE); P->Blade = F.Blade;
		P->RenderTargets[0] = FRenderTargetBinding(BladeTex, ERenderTargetLoadAction::EClear);
		AddDrawScreenPass(GraphBuilder, RDG_EVENT_NAME("Blade"), View, Full(BE), Full(BE), TShaderMapRef<FDVKBladePS>(Map), P);
		FGenerateMips::Execute(GraphBuilder, View.GetFeatureLevel(), BladeTex);
	}

	// 2. Bộ đệm nhiệt: kênh đỏ lấy lớn nhất, kênh alpha cộng dồn mật độ.
	FRDGTextureRef HeatTex = GraphBuilder.CreateTexture(FRDGTextureDesc::Create2D(HE, PF_FloatRGBA, FClearValueBinding::Transparent, Flags, 8), TEXT("DVKFire.Heat"));
	AddClearRenderTargetPass(GraphBuilder, HeatTex, FLinearColor(0, 0, 0, 0));
	if (F.Verts.Num())
	{
		const FRDGBufferRef VB = CreateStructuredBuffer(GraphBuilder, TEXT("DVKFire.Verts"), sizeof(FDVKFireVert), F.Verts.Num(), F.Verts.GetData(), F.Verts.Num() * sizeof(FDVKFireVert));
		const FRDGBufferSRVRef SRV = GraphBuilder.CreateSRV(VB);
		const TShaderMapRef<FDVKSpriteVS> VS(Map);
		const TShaderMapRef<FDVKSpritePS> PS(Map);
		for (int32 I = 0; I < F.Draws.Num(); ++I)
		{
			const FDVKFireFrame::FDraw D = F.Draws[I];
			if (D.Num < 3 || (D.Tex && !R->Tex[I])) { continue; }
			auto* P = GraphBuilder.AllocParameters<FDVKSpritePass>();
			P->VS.Verts = SRV; P->VS.VSize = F.Size; P->VS.First = D.First;
			P->PS.S = S; P->PS.S.OutMin = FVector2f::ZeroVector; P->PS.S.OutSize = FVector2f(HE);
			P->PS.Atlas = D.Tex ? R->Tex[I].GetReference() : GBlackTexture->TextureRHI.GetReference(); P->PS.Dot = D.Tex ? 0.f : 1.f;
			P->RenderTargets[0] = FRenderTargetBinding(HeatTex, ERenderTargetLoadAction::ELoad);
			GraphBuilder.AddPass(RDG_EVENT_NAME("Sprites %d", D.Num / 3), P, ERDGPassFlags::Raster, [P, VS, PS, D, HE](FRHICommandList& Cmd)
			{
				Cmd.SetViewport(0.f, 0.f, 0.f, HE.X, HE.Y, 1.f);
				FGraphicsPipelineStateInitializer G;
				Cmd.ApplyCachedRenderTargets(G);
				G.BlendState = TStaticBlendState<CW_RGBA, BO_Max, BF_One, BF_One, BO_Add, BF_One, BF_One>::GetRHI();
				G.RasterizerState = TStaticRasterizerState<FM_Solid, CM_None>::GetRHI();
				G.DepthStencilState = TStaticDepthStencilState<false, CF_Always>::GetRHI();
				G.BoundShaderState.VertexDeclarationRHI = GEmptyVertexDeclaration.VertexDeclarationRHI;
				G.BoundShaderState.VertexShaderRHI = VS.GetVertexShader();
				G.BoundShaderState.PixelShaderRHI = PS.GetPixelShader();
				G.PrimitiveType = PT_TriangleList;
				SetGraphicsPipelineState(Cmd, G, 0);
				SetShaderParameters(Cmd, VS, VS.GetVertexShader(), P->VS);
				SetShaderParameters(Cmd, PS, PS.GetPixelShader(), P->PS);
				Cmd.DrawPrimitive(0, D.Num / 3, 1);
			});
		}
	}
	FGenerateMips::Execute(GraphBuilder, View.GetFeatureLevel(), HeatTex); // cả khi không có ngọn nào (chỉ rung): mip chưa ghi là rác, ám đỏ cả màn hình

	// 3. Tô màu và trộn lên hình.
	auto* P = GraphBuilder.AllocParameters<FDVKComposePS::FParameters>();
	P->S = S; P->S.OutMin = FVector2f(Output.ViewRect.Min); P->S.OutSize = FVector2f(Output.ViewRect.Size());
	P->Color = Color.Texture;
	const FVector2f CE(Color.Texture->Desc.Extent);
	P->ColorRect = FVector4f(Color.ViewRect.Min.X / CE.X, Color.ViewRect.Min.Y / CE.Y, Color.ViewRect.Width() / CE.X, Color.ViewRect.Height() / CE.Y);
	P->HeatTex = HeatTex; P->BladeTex = BladeTex; P->Blade = F.Blade;
	P->Knobs = FVector4f(F.BladePx, F.Heat, F.Time, F.Dim); P->Kick = FVector4f(F.Zoom, F.Shift.X, F.Shift.Y, F.Halo); P->Burn = F.Burn;
	P->RenderTargets[0] = Output.GetRenderTargetBinding();
	AddDrawScreenPass(GraphBuilder, RDG_EVENT_NAME("Compose"), View, FScreenPassTextureViewport(Output), FScreenPassTextureViewport(Color), TShaderMapRef<FDVKComposePS>(Map), P);
	return MoveTemp(Output);
}
