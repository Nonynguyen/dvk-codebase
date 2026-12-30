// Chế độ chụp nền cho trang mockup: -DVKFXPlate, kèm -DVKFXMatte hoặc -DVKFXKiem. Không chạy khi chơi.
#include "DVKHeavyFX.h"
#include "DVKBladePath.h"
#include "DVKKnight.h"
#include "DVKWeaponFX.h"
#include "DaoVongKiem.h"
#include "Camera/PlayerCameraManager.h"
#include "Components/PointLightComponent.h"
#include "Components/StaticMeshComponent.h"
#include "GameFramework/PlayerController.h"
#include "HAL/IConsoleManager.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "ProceduralMeshComponent.h"

void FDVKHeavyFX::Plate()
{
	Mesh->SetVisibility(false); Light->SetVisibility(false);
	const FDVKBladePath* L = Stroke ? Paths.Find(Stroke) : nullptr;
	const APlayerController* PC = Cast<APlayerController>(K->GetController());
	// Kèm -DVKFXMatte: ẩn người khỏi lượt vẽ chính, giữ bóng, để tách mặt nạ.
	static const bool bMatte = FParse::Param(FCommandLine::Get(), TEXT("DVKFXMatte"));
	if (bMatte) { K->ForEachComponent<UPrimitiveComponent>(true, [](UPrimitiveComponent* C) { C->SetRenderInMainPass(false); C->SetRenderInDepthPass(false); }); }
	// Kèm -DVKFXKiem: phủ xanh lá riêng lưỡi kiếm, tắt quầng sáng, để tách mặt nạ lưỡi (đã trừ chỗ bị người che).
	static const bool bBlade = FParse::Param(FCommandLine::Get(), TEXT("DVKFXKiem"));
	if (bBlade && Glow)
	{
		if (IConsoleVariable* Bloom = IConsoleManager::Get().FindConsoleVariable(TEXT("r.BloomQuality"))) { Bloom->Set(0, ECVF_SetByCode); }
		Glow->SetVectorParameterValue(TEXT("Mau"), FLinearColor(0.f, 1.f, 0.f)); Glow->SetScalarParameterValue(TEXT("Ruc"), 12.f);
		if (K->GetSword()->GetOverlayMaterial() != Glow) { K->GetSword()->SetOverlayMaterial(Glow); }
	}
	if (PC && PC->PlayerCameraManager)
	{
		const FRotator R = PC->PlayerCameraManager->GetCameraRotation(); const FVector C = K->GetActorLocation();
		UE_LOG(LogDVK, Display, TEXT("FXCAM|%llu|%.2f,%.2f,%.2f|%.4f,%.4f,%.4f|%.4f|%.2f,%.2f,%.2f|%.2f,%.2f,%.2f|%.2f,%.2f,%.2f"), GFrameCounter, Eye.X, Eye.Y, Eye.Z, R.Pitch, R.Yaw, R.Roll, PC->PlayerCameraManager->GetFOVAngle(), C.X, C.Y, C.Z, Base.X, Base.Y, Base.Z, Tip.X, Tip.Y, Tip.Z);
	}
	if (L && PC && StrokeAge < 0.9f)
	{
		if (StrokeU >= 1.f)
		{
			FString Out;
			for (int32 I = 0; I < L->U.Num(); I += 2) { const FVector A = StrokeX.TransformPosition(L->Base[I]), Z = StrokeX.TransformPosition(L->Tip[I]); Out += FString::Printf(TEXT("%.4f,%.1f,%.1f,%.1f,%.1f,%.1f,%.1f;"), L->U[I], A.X, A.Y, A.Z, Z.X, Z.Y, Z.Z); }
			UE_LOG(LogDVK, Display, TEXT("FXW|%llu|%s|%s"), GFrameCounter, Stroke->Clip, *Out);
		}
		FString Line;
		for (int32 I = 0; I < L->U.Num(); I += 2)
		{
			FVector2D A, Z;
			PC->ProjectWorldLocationToScreen(StrokeX.TransformPosition(L->Base[I]), A); PC->ProjectWorldLocationToScreen(StrokeX.TransformPosition(L->Tip[I]), Z);
			Line += FString::Printf(TEXT("%.4f,%.1f,%.1f,%.1f,%.1f,%.0f;"), L->U[I], A.X, A.Y, Z.X, Z.Y, (Eye - StrokeX.TransformPosition(L->Tip[I])).Size());
		}
		UE_LOG(LogDVK, Display, TEXT("FXPLATE|%llu|%s|%.4f|%.4f|%s"), GFrameCounter, Stroke->Clip, StrokeU, StrokeAge, *Line);
	}
}
