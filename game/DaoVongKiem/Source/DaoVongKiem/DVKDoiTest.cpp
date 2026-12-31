// -DVKMode=doi: bấm phím P đổi kiếm và phép, phím V đổi tốc độ chạy; mỗi lần đổi kiểm vị trí, góc nhìn, số nhân vật, số bù nhìn.
#include "DVKTestDriver.h"
#include "DVKKnight.h"
#include "DVKPhep.h"
#include "EngineUtils.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "UnrealClient.h"

void ADVKTestDriver::AddSwapTests()
{
	struct FState { FVector Pos; FRotator View; float Peak = 0.f; int32 Bad = 0; };
	const TSharedRef<FState> S = MakeShared<FState>();
	auto Check = [this, S](bool bOk, const FString& What) { S->Bad += !bOk; Out(FString::Printf(TEXT("DOI %s: %s"), bOk ? TEXT("dat") : TEXT("KHONG DAT"), *What)); };
	auto Hold = [this](const FKey K, float Down, float All) { Add(TEXT("phim"), [this, K] { Key(K, true); }, [this, K, Down, All] { if (StepReal > Down) { Key(K, false); } return StepReal > All; }); };
	auto Run = [this, S, Check](float Want, const TCHAR* Name, const FKey Dir = EKeys::W)
	{
		Add(TEXT("chay"), [this, S, Dir] { S->Peak = 0.f; Key(EKeys::LeftShift, true); Key(Dir, true); }, [this, S, Check, Want, Name, Dir]
		{
			S->Peak = FMath::Max(S->Peak, (float)Knight->GetVelocity().Size2D());
			if (StepReal < 0.9) { return false; }
			Key(Dir, false); Key(EKeys::LeftShift, false);
			Check(FMath::Abs(S->Peak - Want) < 0.12f * Want, FString::Printf(TEXT("%s: chay %.0f cm/s, can %.0f"), Name, S->Peak, Want));
			return true;
		});
		AddWait(0.8f);
	};
	auto Swap = [this, S, Check](bool bMagic, float Wait)
	{
		Add(TEXT("doi"), [this, S] { S->Pos = Knight->GetActorLocation(); S->View = PC->GetControlRotation(); Key(EKeys::P, true); }, [this, S, Check, bMagic, Wait]
		{
			if (ADVKKnight* K = Cast<ADVKKnight>(PC->GetPawn())) { Knight = K; }
			if (StepReal > 0.08) { Key(EKeys::P, false); }
			if (StepReal < Wait) { return false; }
			int32 Men = 0, Dum = 0;
			for (TActorIterator<ADVKKnight> It(GetWorld()); It; ++It) { ++Men; }
			for (TActorIterator<ADVKBuNhin> It(GetWorld()); It; ++It) { ++Dum; }
			const float D = FVector::Dist(S->Pos, Knight->GetActorLocation()), A = FMath::Abs(FRotator::NormalizeAxis(S->View.Yaw - PC->GetControlRotation().Yaw));
			Check(Knight->HasMagic() == bMagic && Men == 1 && (bMagic || Dum == 0) && D < 15.f && A < 1.f && Knight->GetSword()->IsVisible() != bMagic,
				FString::Printf(TEXT("sang %s: phep=%d, nhan vat %d, bu nhin %d, lech %.1f cm, lech nhin %.1f do"), bMagic ? TEXT("phep") : TEXT("kiem"), Knight->HasMagic() ? 1 : 0, Men, Dum, D, A));
			return true;
		});
	};
	auto Pic = [this](const TCHAR* N) { Add(TEXT("anh"), [this, N] { FScreenshotRequest::RequestScreenshot(OutDir / N + TEXT(".png"), true, false); }, [this] { return StepReal > 0.4; }); };

	AddWait(2.f);
	Pic(TEXT("1_kiem"));
	Run(320.f, TEXT("kiem x1"));
	Hold(EKeys::V, 0.08f, 0.3f);
	Run(960.f, TEXT("kiem x3"));
	Swap(true, 1.5f);
	Pic(TEXT("2_phep"));
	Run(1710.f, TEXT("phep giu x3"));
	Hold(EKeys::V, 0.08f, 0.3f); Hold(EKeys::V, 0.08f, 0.3f);
	Run(570.f, TEXT("phep x1"), EKeys::S); // chạy lùi lại: phía trước đã sát bù nhìn
	Hold(EKeys::LeftMouseButton, 1.2f, 1.3f);
	Pic(TEXT("3_gio"));
	Hold(EKeys::RightMouseButton, 1.2f, 1.6f);
	Hold(EKeys::Q, 0.1f, 2.f);
	Pic(TEXT("4_loc"));
	Hold(EKeys::E, 0.1f, 2.5f);
	Swap(false, 1.5f);
	Pic(TEXT("5_kiem"));
	Add(TEXT("chem"), [this] { Key(EKeys::LeftMouseButton, true); }, [this, Check]
	{
		if (StepReal > 0.08) { Key(EKeys::LeftMouseButton, false); }
		if (StepReal < 2.0) { return false; }
		Check(Knight->SlashStarts == 1 && Knight->SlashEnds == 1, FString::Printf(TEXT("chem sau khi doi ve: bat dau %d, xong %d"), Knight->SlashStarts, Knight->SlashEnds));
		return true;
	});
	for (int32 I = 0; I < 6; ++I) { Swap(I % 2 == 0, 0.35f); } // bấm dồn
	Add(TEXT("giu W"), [this] { Key(EKeys::LeftShift, true); Key(EKeys::W, true); }, [this] { return StepReal > 0.6; });
	Add(TEXT("doi khi chay"), [this] { Key(EKeys::P, true); }, [this, S, Check]
	{
		if (ADVKKnight* K = Cast<ADVKKnight>(PC->GetPawn())) { Knight = K; }
		if (StepReal > 0.08) { Key(EKeys::P, false); }
		if (StepReal < 1.2) { return false; }
		const float V = Knight->GetVelocity().Size2D();
		Key(EKeys::W, false); Key(EKeys::LeftShift, false);
		Check(Knight->HasMagic() && V > 450.f, FString::Printf(TEXT("doi khi dang giu phim chay: phep=%d, van chay %.0f cm/s"), Knight->HasMagic() ? 1 : 0, V));
		Out(FString::Printf(TEXT("DOI TONG: %s, loi %d"), S->Bad ? TEXT("KHONG DAT") : TEXT("DAT"), S->Bad));
		return true;
	});
}
