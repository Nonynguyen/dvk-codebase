#include "DVKBladePath.h"
#include "Animation/AnimSequence.h"
#include "Animation/Skeleton.h"

FDVKBladePath FDVKBladePath::Read(const UAnimSequence* Clip, FName Bone, const FVector& Root, const FVector& End, float From, float To)
{
	FDVKBladePath P;
	const USkeleton* Skel = Clip ? Clip->GetSkeleton() : nullptr;
	const int32 Leaf = Skel ? Skel->GetReferenceSkeleton().FindBoneIndex(Bone) : INDEX_NONE;
	if (Leaf == INDEX_NONE) { return P; }
	const FReferenceSkeleton& Ref = Skel->GetReferenceSkeleton();
	const int32 K0 = FMath::Max(0, FMath::FloorToInt(From) - 2), K1 = FMath::CeilToInt(To) + 2;
	TArray<FVector> B; TArray<FQuat> Q; TArray<double> R;
	FVector Last = FVector::UpVector;
	for (int32 I = K0; I <= K1; ++I)
	{
		FTransform X = FTransform::Identity;
		const FAnimExtractContext At(FMath::Min((double)I / 30.0, (double)Clip->GetPlayLength()));
		for (int32 J = Leaf; J != INDEX_NONE; J = Ref.GetParentIndex(J)) { FTransform T; Clip->GetBoneTransform(T, FSkeletonPoseBoneIndex(J), At, false); X = X * T; }
		const FVector A = X.TransformPositionNoScale(Root), Z = X.TransformPositionNoScale(End), Dir = (Z - A).GetSafeNormal();
		Q.Add((Q.Num() ? FQuat::FindBetweenNormals(Last, Dir) * Q.Last() : FQuat::FindBetweenNormals(FVector::UpVector, Dir)).GetNormalized());
		B.Add(A); R.Add((Z - A).Size()); Last = Dir;
	}
	// Khoá clip cách nhau 1/30 s, lưỡi quay tới 70 độ mỗi khoá: nội suy cong bậc ba trên mặt cầu, rồi làm mượt.
	constexpr int32 Sub = 16;
	const int32 N = B.Num();
	TArray<FQuat> Tg; Tg.SetNum(N);
	for (int32 I = 0; I < N; ++I) { FQuat::CalcTangents(Q[FMath::Max(I - 1, 0)], Q[I], Q[FMath::Min(I + 1, N - 1)], 0.0, Tg[I]); }
	for (int32 I = 0; I + 1 < N; ++I)
	{
		const FVector B0 = B[FMath::Max(I - 1, 0)], B3 = B[FMath::Min(I + 2, N - 1)];
		for (int32 J = 0; J < Sub; ++J)
		{
			const double T = J / (double)Sub;
			const FVector A = 0.5 * ((2.0 * B[I]) + (B[I + 1] - B0) * T + (2.0 * B0 - 5.0 * B[I] + 4.0 * B[I + 1] - B3) * T * T + (3.0 * B[I] - B0 - 3.0 * B[I + 1] + B3) * T * T * T);
			P.Base.Add(A); P.Tip.Add(A + FQuat::Squad(Q[I], Tg[I], Q[I + 1], Tg[I + 1], T).RotateVector(FVector::UpVector) * R[I]); P.F.Add(K0 + I + (float)T);
		}
	}
	for (int32 Pass = 0; Pass < 3; ++Pass)
	{
		for (TArray<FVector>* L : { &P.Base, &P.Tip })
		{
			const TArray<FVector> Old = *L;
			for (int32 I = 0; I < Old.Num(); ++I) { const int32 W = FMath::Min3(5, I, Old.Num() - 1 - I); FVector Sum = FVector::ZeroVector; for (int32 J = -W; J <= W; ++J) { Sum += Old[I + J]; } (*L)[I] = Sum / (2.0 * W + 1.0); }
		}
	}
	int32 I0 = 0, I1 = P.F.Num();
	while (I0 < I1 && P.F[I0] < From) { ++I0; }
	while (I1 > I0 && P.F[I1 - 1] > To) { --I1; }
	// Bỏ chỗ lưỡi đảo chiều hoặc gần dừng ở hai đầu, nếu không vòng cung bị gãy và cuộn lại.
	double Fast = 0.0;
	const auto Step = [&P](int32 I) { return (P.Tip[I] - P.Tip[I - 1]).Size(); };
	for (int32 I = I0 + 1; I < I1; ++I) { Fast = FMath::Max(Fast, Step(I)); }
	while (I1 - I0 > 12 && Step(I0 + 1) < 0.22 * Fast) { ++I0; }
	while (I1 - I0 > 12 && Step(I1 - 1) < 0.12 * Fast) { --I1; }
	const auto Cut = [I0, I1](auto& L) { L.SetNum(I1); L.RemoveAt(0, I0); };
	Cut(P.Base); Cut(P.Tip); Cut(P.F);
	P.U.Add(0.f);
	for (int32 I = 1; I < P.Tip.Num(); ++I) { P.U.Add(P.U.Last() + (float)(P.Tip[I] - P.Tip[I - 1]).Size()); }
	P.Len = FMath::Max(1.f, P.U.Last());
	double Bent = 0.0;
	for (int32 I = 0; I < P.U.Num(); ++I)
	{
		P.U[I] /= P.Len;
		if (I > 0 && I + 1 < P.U.Num()) { Bent = FMath::Max(Bent, FMath::RadiansToDegrees(FMath::Acos(FMath::Clamp((P.Tip[I] - P.Tip[I - 1]).GetSafeNormal() | (P.Tip[I + 1] - P.Tip[I]).GetSafeNormal(), -1.0, 1.0)))); }
	}
	P.Bend = Bent;
	return P;
}

float FDVKBladePath::At(float Frame) const
{
	for (int32 I = 1; I < F.Num(); ++I) { if (Frame < F[I]) { return FMath::Max(0.f, FMath::GetMappedRangeValueClamped(FVector2f(F[I - 1], F[I]), FVector2f(U[I - 1], U[I]), Frame)); } }
	return 1.f;
}
