#include "DVKGameMode.h"
#include "DVKKnight.h"
#include "DVKTestDriver.h"
#include "DaoVongKiem.h"
#include "Engine/Engine.h"
#include "Engine/World.h"
#include "Framework/Application/SlateApplication.h"
#include "GameFramework/GameUserSettings.h"
#include "HAL/IConsoleManager.h"
#include "Misc/CommandLine.h"
#include "Misc/ConfigCacheIni.h"
#include "Misc/Parse.h"
#include "DynamicRHI.h"
#include "RHI.h"

namespace
{
	/** Tự vừa với máy đang chạy: phủ kín màn hình, chọn mức đồ họa ở lần mở đầu, rồi tự tăng giảm độ nét bên trong để giữ tốc độ. */
	void AutoFit()
	{
		UGameUserSettings* S = GEngine ? GEngine->GetGameUserSettings() : nullptr;
		if (!S || GIsEditor || !FSlateApplication::IsInitialized()) { return; }
		const TCHAR* Cmd = FCommandLine::Get();
		int32 Tmp = 0;
		const bool bForcedSize = FParse::Value(Cmd, TEXT("ResX="), Tmp) || FParse::Param(Cmd, TEXT("windowed"));

		FDisplayMetrics M;
		FDisplayMetrics::RebuildDisplayMetrics(M);
		if (!bForcedSize && M.PrimaryDisplayWidth > 0 && M.PrimaryDisplayHeight > 0)
		{
			S->SetScreenResolution(FIntPoint(M.PrimaryDisplayWidth, M.PrimaryDisplayHeight));
			S->SetFullscreenMode(EWindowMode::WindowedFullscreen);
		}

		// Chỉ chọn mức khi chưa chọn hoặc đã đổi card đồ họa.
		FString LastGpu;
		float VramGb = 0.f;
		GConfig->GetString(TEXT("DVK"), TEXT("AutoGpu"), LastGpu, GGameUserSettingsIni);
		const bool bBench = LastGpu != GRHIAdapterName;
		if (bBench)
		{
			// Không dùng RunHardwareBenchmark để bớt một lượt tải nặng cho card lúc mở. Lưu ý: nó KHÔNG phải nguyên nhân đã chứng minh của lỗi nvlddmkm 153 (tắt AutoFit vẫn gặp).
			// Chọn theo bộ nhớ card; độ nét tự động bên dưới lo phần còn lại.
			FTextureMemoryStats Mem;
			RHIGetTextureMemoryStats(Mem);
			VramGb = Mem.DedicatedVideoMemory / (1024.f * 1024.f * 1024.f);
			S->SetOverallScalabilityLevel(VramGb >= 9.f ? 3 : VramGb >= 7.f ? 2 : 1);
			S->SetResolutionScaleValueEx(100.f);
			// Không xuống dưới High ở hai mục này: thấp hơn là mất Lumen, ánh sáng rừng sẽ khác hẳn.
			S->SetGlobalIlluminationQuality(FMath::Clamp(S->GetGlobalIlluminationQuality(), 2, 3));
			S->SetReflectionQuality(FMath::Clamp(S->GetReflectionQuality(), 2, 3));
			S->SetShadowQuality(FMath::Clamp(S->GetShadowQuality(), 1, 3));
			S->SetFoliageQuality(FMath::Clamp(S->GetFoliageQuality(), 1, 3));
			S->SetViewDistanceQuality(FMath::Clamp(S->GetViewDistanceQuality(), 1, 3));
			S->SetTextureQuality(FMath::Clamp(S->GetTextureQuality(), 1, 3));
			S->SetAntiAliasingQuality(FMath::Clamp(S->GetAntiAliasingQuality(), 2, 3));
			S->SetPostProcessingQuality(FMath::Clamp(S->GetPostProcessingQuality(), 1, 3));
			GConfig->SetString(TEXT("DVK"), TEXT("AutoGpu"), *GRHIAdapterName, GGameUserSettingsIni);
		}

		// Độ nét bên trong tự đổi giữa hai mức; trần giữ quanh 1440 dòng để màn hình 4K không quá tải bộ nhớ.
		const int32 Lines = bForcedSize ? FMath::Max(S->GetScreenResolution().Y, 720) : FMath::Max(M.PrimaryDisplayHeight, 720);
		const float MaxPct = FMath::Clamp(1440.f / Lines * 100.f, 50.f, 100.f);
		const float MinPct = FMath::Clamp(720.f / Lines * 100.f, 35.f, MaxPct);
		auto Set = [](const TCHAR* Name, float V) { if (IConsoleVariable* C = IConsoleManager::Get().FindConsoleVariable(Name)) { C->Set(V, ECVF_SetByGameSetting); } };
		Set(TEXT("r.DynamicRes.OperationMode"), 1.f); // mặc định engine là 0, tắt hẳn
		Set(TEXT("r.DynamicRes.MinScreenPercentage"), MinPct);
		Set(TEXT("r.DynamicRes.MaxScreenPercentage"), MaxPct);
		Set(TEXT("r.DynamicRes.FrameTimeBudget"), 13.3f); // nhắm khoảng 75 khung/giây, còn dư so với ngưỡng 60
		S->SetDynamicResolutionEnabled(true);
		S->ApplySettings(true);
		UE_LOG(LogDVK, Display, TEXT("Tu chinh theo may: man hinh %dx%d, card %s, chon muc lan dau %d (bo nho card %.1f GB), GI %d bong %d co %d texture %d, do net %.0f-%.0f%%"),
			M.PrimaryDisplayWidth, M.PrimaryDisplayHeight, *GRHIAdapterName, bBench, VramGb,
			S->GetGlobalIlluminationQuality(), S->GetShadowQuality(), S->GetFoliageQuality(), S->GetTextureQuality(), MinPct, MaxPct);
	}
}

ADVKGameMode::ADVKGameMode()
{
	DefaultPawnClass = ADVKKnight::StaticClass();
}

void ADVKGameMode::StartPlay()
{
	Super::StartPlay();
	// Các lượt đo cố định cấu hình thì thêm -DVKNoAuto.
	if (!FParse::Param(FCommandLine::Get(), TEXT("DVKNoAuto")) && !FParse::Param(FCommandLine::Get(), TEXT("DVKTest"))) { AutoFit(); }
#if !UE_BUILD_SHIPPING
	if (FParse::Param(FCommandLine::Get(), TEXT("DVKTest")))
	{
		UE_LOG(LogDVK, Display, TEXT("DVKTest: bat che do thu tu dong"));
		GetWorld()->SpawnActor<ADVKTestDriver>();
	}
#endif
}
