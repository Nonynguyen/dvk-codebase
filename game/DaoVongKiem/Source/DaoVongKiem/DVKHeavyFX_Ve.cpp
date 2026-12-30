// Phần vẽ của FDVKHeavyFX: nét chém trơn, vệt nhấn, tia, tàn, bụi. Dùng chung cho mọi vũ khí. Lửa kiểu 7 nằm ở DVKFireSim.
#include "DVKHeavyFX.h"
#include "DVKBladePath.h"
#include "DVKKnight.h"
#include "DVKWeaponFX.h"
#include "DaoVongKiem.h"
#include "HAL/IConsoleManager.h"
#include "Misc/CommandLine.h"
#include "Misc/Crc.h"
#include "Misc/Parse.h"
#include "ProceduralMeshComponent.h"

namespace
{
	TAutoConsoleVariable<float> CVarLine(TEXT("dvk.HeavyFX.Line"), 270.f, TEXT("Nửa chiều dài vệt trắng, cm"));
	const FLinearColor White(1.f, 0.93f, 0.80f), Orange(1.f, 0.22f, 0.035f), Red(0.85f, 0.045f, 0.012f), Black(0.012f, 0.006f, 0.006f);
	FLinearColor Fade(FLinearColor C, float A) { C.A = FMath::Clamp(A, 0.f, 1.f); return C; }
}

void FDVKHeavyFX::Strip(FBuf& B, const FVector& A, const FVector& Z, float WA, float WZ, const FLinearColor& CA, const FLinearColor& CZ) const
{
	const FVector Side = FVector::CrossProduct(Z - A, Eye - (A + Z) * 0.5).GetSafeNormal();
	const int32 N = B.V.Num();
	B.V.Append({ A - Side * WA - Origin, A + Side * WA - Origin, Z - Side * WZ - Origin, Z + Side * WZ - Origin });
	B.UV.Append({ FVector2D(0.5, 0), FVector2D(0.5, 1), FVector2D(0.5, 0), FVector2D(0.5, 1) });
	B.C.Append({ CA, CA, CZ, CZ });
	B.I.Append({ N, N + 2, N + 1, N + 1, N + 2, N + 3 });
}

void FDVKHeavyFX::Puff(FBuf& B, const FVector& P, float R, const FLinearColor& C) const
{
	const FVector F = (Eye - P).GetSafeNormal(), S = FVector::CrossProduct(FVector::UpVector, F).GetSafeNormal() * R, U = FVector::CrossProduct(F, S);
	const int32 N = B.V.Num();
	B.V.Append({ P - S - U - Origin, P - S + U - Origin, P + S - U - Origin, P + S + U - Origin });
	B.UV.Append({ FVector2D(0, 0), FVector2D(0, 1), FVector2D(1, 0), FVector2D(1, 1) });
	B.C.Append({ C, C, C, C });
	B.I.Append({ N, N + 2, N + 1, N + 1, N + 2, N + 3 });
}

void FDVKHeavyFX::Draw()
{
	FBuf Add, Dark;
	Origin = K->GetActorLocation();
	// Vòng cung: nội suy cong giữa các mẫu, vì mỗi khung mũi kiếm đi hơn nửa mét.
	const int32 Num = Trail.Num();
	TArray<FSample> Fine;
	constexpr int32 Steps = 8;
	for (int32 I = 0; I + 1 < Num; ++I)
	{
		const FSample& P0 = Trail[FMath::Max(I - 1, 0)]; const FSample& P1 = Trail[I]; const FSample& P2 = Trail[I + 1]; const FSample& P3 = Trail[FMath::Min(I + 2, Num - 1)];
		for (int32 J = 0; J < Steps; ++J)
		{
			const float T = J / (float)Steps;
			const auto Cat = [T](const FVector& A, const FVector& B, const FVector& C, const FVector& D) { return 0.5 * ((2.0 * B) + (C - A) * T + (2.0 * A - 5.0 * B + 4.0 * C - D) * T * T + (3.0 * B - A - 3.0 * C + D) * T * T * T); };
			// Lưỡi quay quanh tay: nội suy hướng lưỡi trên mặt cầu, nội suy thẳng mũi kiếm sẽ gãy khúc.
			const FVector A = P1.Tip - P1.Base, Z = P2.Tip - P2.Base, B0 = Cat(P0.Base, P1.Base, P2.Base, P3.Base);
			const FVector Dir = FQuat::Slerp(FQuat::Identity, FQuat::FindBetweenVectors(A, Z), T).RotateVector(A.GetSafeNormal());
			Fine.Add({ B0, B0 + Dir * A.Size(), FMath::Lerp(P1.Age, P2.Age, T), 0.f });
		}
	}
	if (Num > 0) { Fine.Add(Trail.Last()); }
	const auto Band = [this, &Fine](FBuf& B, float In, float Out, const FLinearColor& C, float Alpha)
	{
		for (int32 I = 0; I < Fine.Num(); ++I)
		{
			const FSample& S = Fine[I];
			const float A = Alpha * FMath::Pow(FMath::Max(0.f, 1.f - S.Age / TrailAge), 1.3f) * FMath::Min(1.f, I / 6.f), Narrow = FMath::Lerp(Out, In, 0.55f * S.Age / TrailAge);
			const int32 N = B.V.Num();
			B.V.Append({ FMath::Lerp(S.Base, S.Tip, In) - Origin, FMath::Lerp(S.Base, S.Tip, Narrow) - Origin });
			B.UV.Append({ FVector2D(0.5, 0), FVector2D(0.5, 1) });
			B.C.Append({ Fade(C, A), Fade(C, A) });
			if (I > 0) { B.I.Append({ N - 2, N, N - 1, N - 1, N, N + 1 }); }
		}
	};
	Band(Dark, FMath::Lerp(0.62f, 0.42f, Power), 1.04f, Black, FMath::Lerp(0.5f, 0.85f, Power));
	Band(Dark, 0.78f, 1.05f, FLinearColor(0.75f, 0.03f, 0.01f), 0.75f);
	Band(Add, 0.97f, 1.02f, Orange * 0.35f, 0.5f);
	DrawStroke();

	// Vệt chém thẳng: lõi trắng, quầng cam; tắt thì còn nét đen mảnh.
	if (LineAge < 0.42f)
	{
		const float Life = bArc ? 0.15f : LineLife, L = bArc ? FMath::Lerp(95.f, 210.f, Power) : CVarLine.GetValueOnGameThread(), Thick = bArc ? FMath::Lerp(0.16f, 0.34f, Power) : 1.f, G = LineAge / Life;
		const FVector Mid = bArc ? LineAt + LineDir * L * 0.4f : LineAt;
		const float Wide = LineAge < Life ? FMath::Min(1.f, 0.35f + LineAge / 0.035f) * FMath::Pow(FMath::Max(0.f, 1.f - G), 0.55f) : 0.f;
		const float Ink = bArc ? 0.f : FMath::Clamp((LineAge - 0.12f) / 0.08f, 0.f, 1.f) * FMath::Clamp((0.42f - LineAge) / 0.18f, 0.f, 1.f);
		const float Grow = FMath::Min(1.f, 0.55f + LineAge / 0.06f);
		constexpr int32 Seg = 14;
		for (int32 I = 0; I < Seg; ++I)
		{
			const float A = 2.f * I / Seg - 1.f, Z = 2.f * (I + 1) / Seg - 1.f;
			const FVector PA = Mid + LineDir * A * L * Grow, PZ = Mid + LineDir * Z * L * Grow;
			// Nhọn hai đầu, và nhọn dần khi chạm đất để không bị mặt đất cắt cụt.
			const auto Slim = [this](float U, const FVector& P) { return (1.f - FMath::Pow(FMath::Abs(U), 2.4f)) * FMath::Clamp((float)(P.Z - Floor) / 55.f, 0.f, 1.f); };
			const float WA = Thick * Slim(A, PA), WZ = Thick * Slim(Z, PZ);
			if (Wide > 0.f)
			{
				Strip(Add, PA, PZ, 26.f * WA * Wide, 26.f * WZ * Wide, Fade(Orange * 0.3f, 0.06f * Wide), Fade(Orange * 0.3f, 0.06f * Wide));
				Strip(Add, PA, PZ, 9.f * WA * Wide, 9.f * WZ * Wide, Fade(Orange, 0.16f * Wide), Fade(Orange, 0.16f * Wide));
				Strip(Add, PA, PZ, 5.6f * WA * Wide, 5.6f * WZ * Wide, White, White);
			}
			if (Ink > 0.f) { Strip(Dark, PA, PZ, 1.9f * WA, 1.9f * WZ, Fade(Black, 0.95f * Ink), Fade(Black, 0.95f * Ink)); }
		}
	}
	if (Heat > 0.02f) { Strip(Add, Base, Tip, 7.f, 0.5f, Fade(Red, 0.02f * Heat), Fade(Red, 0.02f * Heat)); }

	for (const FBit& B : Bits)
	{
		const float G = B.Age / B.Life;
		if (B.Kind == EKind::Dust) { Puff(Dark, B.P, B.Size * (1.f + 2.4f * FMath::Sqrt(G)), FLinearColor(0.20f, 0.17f, 0.14f, 0.42f * (1.f - G) * FMath::Min(1.f, B.Age / 0.04f))); continue; }
		const FLinearColor C = FMath::Lerp(FLinearColor(0.55f, 0.15f, 0.022f), Red * 0.35f, G);
		if (B.Kind == EKind::Spark) { const float Near = FMath::Clamp((float)(B.P - Eye).Size() / 320.f - 0.25f, 0.f, 1.f); Strip(Add, B.P - B.V * 0.022f, B.P, B.Size * 0.35f * Near, B.Size * Near, Fade(C, 0.1f), Fade(C, 1.f - G * G)); }
		else { Puff(Add, B.P, B.Size * (1.f - 0.5f * G), Fade(C, (1.f - G * G) * (0.65f + 0.35f * FMath::Sin(Time * 21.f + B.Seed * 50.f)))); }
	}
	Mesh->SetWorldLocation(Origin);
	if (Add.V.Num() || Dark.V.Num() || bDrawn)
	{
		bDrawn = Add.V.Num() || Dark.V.Num();
		Mesh->SetWorldLocation(Origin);
		Push(0, Add); Push(1, Dark);
	}
}

void FDVKHeavyFX::DrawStroke()
{
	// Theo video slash-effect: lưới vòng cung UV vuông, trượt ảnh theo lưỡi, bào mòn bằng nhiễu, mép sáng, thêm lớp gió.
	// -DVKFXPlate: không vẽ, chỉ ghi đường kiếm trên màn hình cho trang mockup.
	static const bool bPlate = FParse::Param(FCommandLine::Get(), TEXT("DVKFXPlate"));
	if (bPlate)
	{
		Plate();
		return;
	}
	FBuf Net, Wind, Fire;
	const float Pw = Stroke ? Stroke->Power : 0.f, Life = 0.27f + 0.12f * Pw, Burn = 0.42f + 0.16f * Pw;
	const FDVKBladePath* P = Stroke ? Paths.Find(Stroke) : nullptr;
	if (P && P->U.Num() > 2 && StrokeAge < Burn)
	{
		const float G = StrokeAge / Life;
		const auto Ring = [&](FBuf& B, float In, float Out, float Lag, const FLinearColor& C, float Along, float Across)
		{
			for (int32 I = 0; I < P->U.Num(); ++I)
			{
				if (I > 1 && P->U[I - 1] + Lag > StrokeU) { break; } // không vẽ trước lưỡi kiếm
				const FVector A = StrokeX.TransformPosition(P->Base[I]), Z = StrokeX.TransformPosition(P->Tip[I]), O = FMath::Lerp(A, Z, Out);
				const FVector T = StrokeX.TransformVector(P->Tip[FMath::Min(I + 1, P->U.Num() - 1)] - P->Tip[FMath::Max(I - 1, 0)]).GetSafeNormal();
				FVector L = (Z - A) * (Out - In);
				const double Wd = L.Size();
				const FVector Side = FVector::CrossProduct(T, (Eye - O).GetSafeNormal()).GetSafeNormal() * StrokeSide;
				L = FMath::Lerp(L, Side * Wd, StrokeTilt * FMath::SmoothStep(-0.6, 0.1, Side | L.GetSafeNormal())).GetSafeNormal() * Wd;
				const double U = FMath::Clamp(1.0 + P->U[I] - StrokeU + Lag, -0.5, 1.5), W = P->U[I] * P->Len / Along + StrokeSeed + Time * 0.5;
				const int32 N = B.V.Num();
				B.V.Append({ O - L - Origin, O - Origin });
				B.UV.Append({ FVector2D(U, 0), FVector2D(U, 1) });
				B.UW.Append({ FVector2D(W, StrokeSeed * 3.0), FVector2D(W, StrokeSeed * 3.0 + Across) });
				B.C.Append({ C, C });
				if (I > 0) { B.I.Append({ N - 2, N, N - 1, N - 1, N, N + 1 }); }
			}
		};
		const float Ero = FMath::Lerp(0.40f, 1.02f, FMath::Pow(FMath::Clamp(G, 0.f, 1.f), 0.8f)), EroW = FMath::Lerp(0.55f, 1.f, FMath::Clamp(G / 1.2f, 0.f, 1.f));
		if (G < 1.f) { Ring(Net, FMath::Lerp(0.66f, 0.50f, Pw), 1.02f, 0.f, FLinearColor(FMath::Lerp(0.5f, 1.f, Pw) * (1.f - G), 1.f, 0.f, Ero), 330.f, 0.34f); }
		if (G < 1.2f) { Ring(Wind, FMath::Lerp(0.55f, 0.38f, Pw), 1.12f, -0.03f, FLinearColor(0.f, 0.20f, 0.f, EroW), 420.f, 0.5f); }

		// Lưỡi lửa bám cung chém, bốc lên và toả ra ngoài, tàn chậm hơn nét chính.
		const float Q = FMath::Clamp(StrokeAge / Burn, 0.f, 1.f), High = FMath::Lerp(20.f, 40.f, Pw) * (0.75f + 0.6f * FMath::Sqrt(Q)), EroF = FMath::Lerp(0.16f, 1.05f, FMath::Pow(Q, 1.25f));
		for (const float Row : { 0.98f, 0.80f })
		{
			if (bPlain) { break; }
			for (int32 I = 0; I < P->U.Num(); ++I)
			{
				if (I > 1 && P->U[I - 1] > StrokeU) { break; }
				const FVector A = StrokeX.TransformPosition(P->Base[I]), Z = StrokeX.TransformPosition(P->Tip[I]);
				const FVector T = StrokeX.TransformVector(P->Tip[FMath::Min(I + 1, P->U.Num() - 1)] - P->Tip[FMath::Max(I - 1, 0)]).GetSafeNormal();
				// Ngọn lửa hướng lên, hơi ra ngoài và ngả về đuôi; luôn vuông góc với đường đi để không bị xẹp ở cung dựng đứng.
				FVector Up = FVector(0, 0, 1.0) + (Z - A).GetSafeNormal() * 0.55;
				Up = (Up - T * (Up | T)).GetSafeNormal(UE_SMALL_NUMBER, FVector::UpVector) - T * 0.35;
				const FVector O = FMath::Lerp(A, Z, Row) + FVector(0, 0, 26.0 * Q * Q);
				const double U = FMath::Clamp(1.0 + P->U[I] - StrokeU, -0.5, 1.5), Along = P->U[I] * P->Len / 210.0 + StrokeSeed * 5.0 + Row, Rise = StrokeSeed - Time * 1.1;
				const int32 N = Fire.V.Num();
				const FLinearColor C(0.f, Row > 0.9f ? 0.9f : 0.6f, 0.f, EroF);
				Fire.V.Append({ O - Up * 4.0 - Origin, O + Up * High * (Row > 0.9f ? 1.0 : 0.7) - Origin });
				Fire.UV.Append({ FVector2D(U, 0), FVector2D(U, 1) });
				Fire.UW.Append({ FVector2D(Rise, Along), FVector2D(Rise + 0.42, Along) }); // xoay nhiễu 90 độ: vệt dài thành lưỡi lửa đứng
				Fire.C.Append({ C, C });
				if (I > 0) { Fire.I.Append({ N - 2, N, N - 1, N - 1, N, N + 1 }); }
			}
		}
	}
	FBuf None;
	Push(4, Fire);
	Push(2, bPlain ? None : Net); Push(3, bPlain ? None : Wind);
	Push(5, bPlain ? Net : None); Push(6, bPlain ? Wind : None);
}

void FDVKHeavyFX::Push(int32 Section, FBuf& B)
{
	if (B.V.Num() < 3 || B.I.Num() < 3) { if (Time < 4.f) { return; } Mesh->ClearMeshSection(Section); return; }
	if (Bam()) { UE_LOG(LogDVK, Display, TEXT("BAM net|%llu|%d|%d|%08x|%08x"), GFrameCounter, Section, B.V.Num(), FCrc::MemCrc32(B.V.GetData(), B.V.Num() * sizeof(FVector)), FCrc::MemCrc32(B.C.GetData(), B.C.Num() * sizeof(FLinearColor))); }
	TArray<FVector> Nrm; Nrm.Init(FVector::UpVector, B.V.Num());
	Mesh->CreateMeshSection_LinearColor(Section, B.V, B.I, Nrm, B.UV, B.UW, TArray<FVector2D>(), TArray<FVector2D>(), B.C, TArray<FProcMeshTangent>(), false, false);
	if (Mats[Section]) { Mesh->SetMaterial(Section, Mats[Section]); }
}
