// -DVKMode=lang: đi hết làng theo kit/reference/thu_lang.csv (ten,x,y,z,viec,nhin_x,nhin_y,nhin_z; cm), vào từng nhà, lên xuống điểm ngắm, ra cầu tàu rồi về.
// -DVKLangTep=thu_laudai.csv: đi theo tệp mốc khác trong kit/reference (lâu đài).
// -DVKLangTu=<tên mốc> -DVKLangDen=<tên mốc>: chỉ đi một đoạn. -DVKRun: chạy ở ngoài phố; trong nhà và cầu thang luôn đi bộ.
#include "DVKTestDriver.h"
#include "DVKKnight.h"
#include "Components/CapsuleComponent.h"
#include "Engine/World.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/SpringArmComponent.h"
#include "Misc/FileHelper.h"
#include "Misc/Parse.h"
#include "Misc/Paths.h"

void ADVKTestDriver::AddLangTests()
{
	struct FMoc { FString Ten; FVector P, Nhin; bool bNgam; };
	TArray<FString> Dong; TArray<FMoc> Moc;
	FString Tep = TEXT("thu_lang.csv"); FParse::Value(FCommandLine::Get(), TEXT("DVKLangTep="), Tep);
	FFileHelper::LoadFileToStringArray(Dong, *FPaths::ConvertRelativePathToFull(FPaths::ProjectDir() / TEXT("../../kit/reference") / Tep));
	for (int32 I = 1; I < Dong.Num(); ++I)
	{
		TArray<FString> C; Dong[I].ParseIntoArray(C, TEXT(","), false);
		if (C.Num() < 8) { continue; }
		Moc.Add({ C[0], FVector(FCString::Atod(*C[1]), FCString::Atod(*C[2]), FCString::Atod(*C[3])), FVector(FCString::Atod(*C[5]), FCString::Atod(*C[6]), FCString::Atod(*C[7])), C[4] == TEXT("ngam") });
	}
	FString Tu, Den; FParse::Value(FCommandLine::Get(), TEXT("DVKLangTu="), Tu); FParse::Value(FCommandLine::Get(), TEXT("DVKLangDen="), Den);
	int32 A = 0, B = Moc.Num() - 1;
	if (!Tu.IsEmpty()) { A = FMath::Max(0, Moc.IndexOfByPredicate([&Tu](const FMoc& M) { return M.Ten == Tu; })); }
	if (!Den.IsEmpty()) { for (int32 I = A; I < Moc.Num(); ++I) { if (Moc[I].Ten == Den) { B = I; break; } } }
	if (!Moc.IsValidIndex(A)) { Add(TEXT("lang"), [this] { Out(TEXT("LOI: khong doc duoc thu_lang.csv")); }, [] { return true; }); return; }
	const auto Dat = [this](FVector P)
	{
		FHitResult Hit; FCollisionQueryParams Q; Q.AddIgnoredActor(Knight);
		if (GetWorld()->LineTraceSingleByChannel(Hit, P + FVector(0, 0, 120), P - FVector(0, 0, 600), ECC_Pawn, Q)) { P.Z = Hit.ImpactPoint.Z; }
		Knight->SetActorLocation(P + FVector(0, 0, Knight->GetCapsuleComponent()->GetScaledCapsuleHalfHeight() + 5.f), false, nullptr, ETeleportType::TeleportPhysics);
	};
	const FMoc Dau = Moc[A];
	Add(TEXT("lang dat"), [this, Dat, Dau] { SetFast(false); Key(EKeys::W, false); Dat(Dau.P); }, [this] { return StepReal > 1.0; });
	const bool bRun = FParse::Param(FCommandLine::Get(), TEXT("DVKRun"));
	for (int32 I = A + 1; I <= B; ++I)
	{
		const FMoc M = Moc[I];
		const bool bTrong = M.Ten.Contains(TEXT("_")) && !M.Ten.StartsWith(TEXT("re_")) && !M.Ten.StartsWith(TEXT("V"));
		Add(TEXT("lang ") + M.Ten, [this, bRun, bTrong]
		{
			SetFast(true); Best = 1e9f; BestAt = 0; DetourUntil = 0; Tries = 0; bOnRoute = true; LastPos = Knight->GetActorLocation(); Key(EKeys::LeftShift, bRun && !bTrong);
		},
		[this, M, bTrong, Dat]
		{
			const FVector P = Knight->GetActorLocation(); const float D = FVector::Dist2D(P, M.P), Dz = Feet() - M.P.Z;
			if (D < Best - 5.f) { Best = D; BestAt = StepGame; }
			float Yaw = (M.P - P).Rotation().Yaw;
			if (StepGame < DetourUntil) { Yaw += (Tries % 2) ? 70.f : -70.f; }
			else if (StepGame - BestAt > 2.0)
			{
				++Tries; ++StuckCount; Out(FString::Printf(TEXT("KET gan (%.0f, %.0f, %.0f) khi toi %s, con %.0f cm, lan %d"), P.X, P.Y, Feet(), *M.Ten, D, Tries));
				DetourUntil = StepGame + 0.5 + 0.3 * Tries; Best = 1e9f; BestAt = DetourUntil;
			}
			PC->SetControlRotation(FRotator(-8.f, Yaw, 0)); Key(EKeys::W, true);
			if (Tries > 4) { ++Teleports; Out(FString::Printf(TEXT("THAT BAI: khong toi duoc %s, dich chuyen"), *M.Ten)); Key(EKeys::W, false); Dat(M.P); return true; }
			if (D > (bTrong ? 35.f : 90.f)) { return false; }
			Out(FString::Printf(TEXT("TOI %s chan_z=%.0f can=%.0f lech=%.0f can_camera=%.0f%s"), *M.Ten, Feet(), M.P.Z, Dz, FVector::Dist(Knight->GetArm()->GetComponentLocation(), Knight->GetArm()->GetSocketLocation(USpringArmComponent::SocketName)), FMath::Abs(Dz) > 60.f ? TEXT(" SAI TANG") : TEXT("")));
			bOnRoute = false; return true;
		});
		if (M.bNgam)
		{
			Add(TEXT("ngam ") + M.Ten, [this, M]
			{
				SetFast(false); Key(EKeys::W, false); const FVector V = M.Nhin - (Knight->GetActorLocation() + FVector(0, 0, 65)); PC->SetControlRotation(FRotator(V.Rotation().Pitch, V.Rotation().Yaw, 0)); Knight->SetActorRotation(FRotator(0, V.Rotation().Yaw, 0));
			}, [this] { return StepReal > 2.5; });
			Add(TEXT("chup ") + M.Ten, [this, M] { Shot(TEXT("dung_") + M.Ten); }, [this] { return StepReal > 0.5; });
		}
	}
	if (Moc[B].Ten.StartsWith(TEXT("T02")))
	{
		// Lao ra ba mép cầu tàu: tường vô hình phải chặn, chân vẫn trên mặt cầu.
		for (const float Yaw : { 75.f, 165.f, -15.f })
		{
			Add(TEXT("mep cau"), [this, Yaw] { SetFast(false); PC->SetControlRotation(FRotator(-10.f, Yaw, 0)); Slot0 = Knight->GetActorLocation(); Key(EKeys::LeftShift, true); Key(EKeys::W, true); }, [this, Yaw]
			{
				if (StepReal > 1.6 && StepReal < 1.75) { Key(EKeys::SpaceBar, true); } else { Key(EKeys::SpaceBar, false); }
				if (StepReal < 4.0) { return false; }
				Key(EKeys::W, false); Key(EKeys::LeftShift, false);
				Out(FString::Printf(TEXT("MEP CAU huong %.0f: di %.1f m, chan z=%.0f (mat cau 120)%s"), Yaw, FVector::Dist2D(Knight->GetActorLocation(), Slot0) / 100, Feet(), Feet() < 100.f ? TEXT(" LOI ROI") : TEXT("")));
				return true;
			});
		}
	}
	Add(TEXT("lang het"), [this] { SetFast(false); Key(EKeys::W, false); Key(EKeys::LeftShift, false); }, [] { return true; });
}
