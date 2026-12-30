#include "DVKMiniMap.h"
#include "Camera/PlayerCameraManager.h"
#include "Engine/GameViewportClient.h"
#include "Engine/Texture2D.h"
#include "Engine/World.h"
#include "Fonts/FontMeasure.h"
#include "Framework/Application/SlateApplication.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "HAL/IConsoleManager.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "Rendering/DrawElements.h"
#include "Rendering/SlateRenderer.h"
#include "Styling/CoreStyle.h"
#include "Widgets/SLeafWidget.h"

namespace
{
	constexpr float IslandM = 600.f;                 // ảnh phủ 600 m, tâm đảo ở giữa, trên là bắc (+X), phải là đông (+Y)
	const FVector2f VillageM(-45.f, 66.5f);          // V03 trong kit/reference/route_lang.csv: (bắc, đông)
	int32 GMode = 0; FAutoConsoleVariableRef CVarMode(TEXT("dvk.BanDo"), GMode, TEXT("0 mini map, 1 ca dao, 2 tat"));
	const FColor Ink(236, 231, 217), Amber(255, 196, 70), Dark(24, 22, 18);
}

class SDVKMiniMap : public SLeafWidget
{
public:
	SLATE_BEGIN_ARGS(SDVKMiniMap) {}
		SLATE_ARGUMENT(TWeakObjectPtr<UWorld>, World)
		SLATE_ARGUMENT(UTexture2D*, Map)
	SLATE_END_ARGS()

	void Construct(const FArguments& Args)
	{
		World = Args._World; Brush.SetResourceObject(Args._Map); Brush.ImageSize = FVector2D(2048.);
		SetVisibility(EVisibility::HitTestInvisible); SetCanTick(true);
	}
	virtual FVector2D ComputeDesiredSize(float) const override { return FVector2D(1.); }

	virtual void Tick(const FGeometry& G, const double Now, const float Dt) override
	{
		SLeafWidget::Tick(G, Now, Dt);
		const APlayerController* PC = World.IsValid() ? World->GetFirstPlayerController() : nullptr;
		const bool bDown = PC && PC->IsInputKeyDown(EKeys::M);
		if (bDown && !bWas) { GMode = (GMode + 1) % 3; }
		bWas = bDown; Invalidate(EInvalidateWidgetReason::Paint);
	}

	virtual int32 OnPaint(const FPaintArgs&, const FGeometry& G, const FSlateRect&, FSlateWindowElementList& Out, int32 Layer, const FWidgetStyle&, bool) const override
	{
		const APlayerController* PC = World.IsValid() ? World->GetFirstPlayerController() : nullptr;
		const APawn* Pawn = PC ? PC->GetPawn() : nullptr;
		if (GMode == 2 || !Pawn || !PC->PlayerCameraManager) { return Layer; }

		const bool bBig = GMode == 1;
		const FVector2f Size(G.GetLocalSize());
		const float Rad = bBig ? Size.Y * .42f : 125.f, Range = bBig ? 300.f : 65.f;      // điểm ảnh, mét
		const FVector2f C = bBig ? Size * .5f : FVector2f(Size.X - Rad - 28.f, Rad + 28.f);
		const FVector2f Me(Pawn->GetActorLocation().X / 100., Pawn->GetActorLocation().Y / 100.), Mid = bBig ? FVector2f::ZeroVector : Me;
		const float Cam = bBig ? 0.f : FMath::DegreesToRadians(PC->PlayerCameraManager->GetCameraRotation().Yaw);
		const float Cs = FMath::Cos(Cam), Sn = FMath::Sin(Cam), Px = Rad / Range;
		auto ToWorld = [&](const FVector2f& S) { return Mid + FVector2f(-S.Y * Cs - S.X * Sn, -S.Y * Sn + S.X * Cs) / Px; };
		auto ToScreen = [&](const FVector2f& W) { const FVector2f D = (W - Mid) * Px; return FVector2f(-D.X * Sn + D.Y * Cs, -D.X * Cs - D.Y * Sn); };

		const FSlateRenderTransform& X = G.GetAccumulatedRenderTransform();
		const FSlateResourceHandle Tex = FSlateApplication::Get().GetRenderer()->GetResourceHandle(Brush);
		const FSlateResourceHandle White = FSlateApplication::Get().GetRenderer()->GetResourceHandle(*FCoreStyle::Get().GetBrush("GenericWhiteBox"));
		auto Poly = [&](const FSlateResourceHandle& H, const TArray<FVector2f>& P, const FColor& Col, bool bMap, int32 L)      // đa giác lồi, tâm quạt là đỉnh đầu
		{
			TArray<FSlateVertex> V; TArray<SlateIndex> I;
			for (const FVector2f& S : P)
			{
				const FVector2f W = ToWorld(S);
				V.Add(FSlateVertex::Make<ESlateVertexRounding::Disabled>(X, C + S, bMap ? FVector2f(W.Y / IslandM + .5f, .5f - W.X / IslandM) : FVector2f(.5f), Col));
			}
			for (int32 K = 1; K + 1 < P.Num(); ++K) { I.Append({ SlateIndex(0), SlateIndex(K), SlateIndex(K + 1) }); }
			FSlateDrawElement::MakeCustomVerts(Out, L, H, V, I, nullptr, 0, 0);
		};
		auto Disc = [](float R) { TArray<FVector2f> P; P.Add(FVector2f::ZeroVector); for (int32 K = 0; K <= 64; ++K) { const float A = K * UE_TWO_PI / 64.f; P.Add(FVector2f(FMath::Cos(A), FMath::Sin(A)) * R); } return P; };
		auto Arrow = [&](const FVector2f& At, float A, float S, const FColor& Col, int32 L)      // A = 0 là chỉ lên
		{
			const float Ca = FMath::Cos(A), Sa = FMath::Sin(A);
			auto T = [&](float U, float W) { return At + FVector2f(U * Ca - W * Sa, U * Sa + W * Ca) * S; };
			Poly(White, { T(0.f, -1.f), T(.72f, .8f), T(0.f, .42f), T(-.72f, .8f) }, Col, false, L);
		};
		auto Text = [&](const FString& S, const FVector2f& At, int32 Pt, const FColor& Col, int32 L)
		{
			const FSlateFontInfo F = FCoreStyle::GetDefaultFontStyle("Bold", Pt, FFontOutlineSettings(2, FLinearColor(Dark)));
			const FVector2f W(FSlateApplication::Get().GetRenderer()->GetFontMeasureService()->Measure(S, F));
			FSlateDrawElement::MakeText(Out, L, G.ToPaintGeometry(W, FSlateLayoutTransform(C + At - W * .5f)), S, F, ESlateDrawEffect::None, FLinearColor(Col));
		};

		Poly(White, Disc(Rad + 4.f), Dark, false, Layer);
		Poly(Tex, Disc(Rad), FColor::White, true, Layer + 1);

		const struct { const TCHAR* Ten; FVector2f P; } Places[] = { { TEXT("CHIẾN TRƯỜNG"), FVector2f(-14.f, 215.f) }, { TEXT("CẦU TÀU"), FVector2f(1.f, 280.f) }, { TEXT("LÂU ĐÀI"), FVector2f(0.f, 0.f) }, { TEXT("NHÀ NGUYỆN"), FVector2f(85.f, -8.f) }, { TEXT("BẮT ĐẦU"), FVector2f(-172.f, -160.f) } };
		for (const auto& P : Places) { const FVector2f Q = ToScreen(P.P); if (Q.Size() < Rad - (bBig ? 0.f : 30.f)) { Text(P.Ten, Q + FVector2f(0.f, bBig ? -14.f : 0.f), bBig ? 12 : 9, Ink, Layer + 3); } }

		// Làng: chấm nếu trong tầm, mũi tên ở mép nếu còn xa
		const FVector2f Vs = ToScreen(VillageM); const float Far = (VillageM - Me).Size();
		if (Vs.Size() < Rad - 16.f) { Text(TEXT("LÀNG"), Vs, bBig ? 16 : 12, Amber, Layer + 3); }
		else { const FVector2f D = Vs.GetSafeNormal(); Arrow(D * (Rad - 13.f), FMath::Atan2(D.X, -D.Y), 12.f, Amber, Layer + 3); }
		Arrow(ToScreen(Me), FMath::DegreesToRadians(Pawn->GetActorRotation().Yaw) - Cam, bBig ? 17.f : 15.f, Dark, Layer + 4);
		Arrow(ToScreen(Me), FMath::DegreesToRadians(Pawn->GetActorRotation().Yaw) - Cam, bBig ? 13.f : 11.f, Ink, Layer + 5);
		Text(Far > 30.f ? FString::Printf(TEXT("Làng %d m   [M]"), FMath::RoundToInt(Far)) : FString(TEXT("Làng   [M]")), FVector2f(0.f, Rad + 20.f), 12, Ink, Layer + 3);
		return Layer + 5;
	}

private:
	TWeakObjectPtr<UWorld> World;
	FSlateBrush Brush;
	bool bWas = false;
};

void UDVKMiniMap::OnWorldBeginPlay(UWorld& World)
{
	Super::OnWorldBeginPlay(World);
	UGameViewportClient* VC = World.GetGameViewport();
	if (!VC || FParse::Param(FCommandLine::Get(), TEXT("DVKTest"))) { return; }
	Map = LoadObject<UTexture2D>(nullptr, TEXT("/Game/DVK/V2/FX/T_BanDo.T_BanDo"));
	if (!Map) { UE_LOG(LogTemp, Warning, TEXT("DVKMiniMap: thieu T_BanDo")); return; }
	VC->AddViewportWidgetContent(SAssignNew(Widget, SDVKMiniMap).World(&World).Map(Map), 9);
}

void UDVKMiniMap::Deinitialize()
{
	if (Widget.IsValid()) { if (UGameViewportClient* VC = GetWorld() ? GetWorld()->GetGameViewport() : nullptr) { VC->RemoveViewportWidgetContent(Widget.ToSharedRef()); } Widget.Reset(); }
	Super::Deinitialize();
}
