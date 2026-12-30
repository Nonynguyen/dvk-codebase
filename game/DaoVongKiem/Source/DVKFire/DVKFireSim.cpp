#include "DVKFireSim.h"
#include "DVKFire.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/Texture2D.h"
#include "Engine/World.h"
#include "GameFramework/Actor.h"
#include "HAL/IConsoleManager.h"
#include "Misc/CommandLine.h"
#include "Misc/Crc.h"
#include "Misc/Parse.h"
#include "SceneView.h"

DEFINE_LOG_CATEGORY_STATIC(LogDVKFire, Log, All);

namespace
{
	// Số của từng vũ khí nằm trong FDVKFireLook. Các biến này chỉ để thử: từ 0 trở lên thì đè lên hồ sơ, ví dụ -dpcvars=dvk.Lua.Luong=1.5
	TAutoConsoleVariable<float> CDay(TEXT("dvk.Lua.Day"), -1.f, TEXT("Độ dày nét chém; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CLuong(TEXT("dvk.Lua.Luong"), -1.f, TEXT("Lượng lửa; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CCo(TEXT("dvk.Lua.Co"), -1.f, TEXT("Cỡ ngọn lửa; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CLau(TEXT("dvk.Lua.Lau"), -1.f, TEXT("Cháy lâu; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CNung(TEXT("dvk.Lua.Nung"), -1.f, TEXT("Độ nung của lưỡi; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CAura(TEXT("dvk.Lua.Aura"), -1.f, TEXT("Lượng aura; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CCoAura(TEXT("dvk.Lua.CoAura"), -1.f, TEXT("Cỡ aura; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CIdleNung(TEXT("dvk.Lua.NungNghi"), -1.f, TEXT("Độ nung khi không chém; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CIdleAura(TEXT("dvk.Lua.AuraNghi"), -1.f, TEXT("Aura khi không chém; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CQuang(TEXT("dvk.Lua.Quang"), -1.f, TEXT("Quầng sáng quanh lưỡi; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CNhip(TEXT("dvk.Lua.NhipNghi"), -1.f, TEXT("Tốc độ lửa trên lưỡi khi không chém; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CLan(TEXT("dvk.Lua.LanGiay"), -1.f, TEXT("Số giây đường cháy đi từ mũi xuống gốc lưỡi khi bật; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CGiat(TEXT("dvk.Lua.Rung"), -1.f, TEXT("Rung thêm cả khung hình lúc đòn đâm trúng; âm: theo hồ sơ vũ khí"));
	TAutoConsoleVariable<float> CToi(TEXT("dvk.Lua.ToiNen"), 0.f, TEXT("Làm tối nền như trang mockup: 0 giữ màu cảnh, 1 tối"));
	float Or(const TAutoConsoleVariable<float>& C, float V) { const float O = C.GetValueOnGameThread(); return O >= 0.f ? O : V; }

	struct FAtlas { const TCHAR* Name; double Wh; };
	constexpr FAtlas Atlas[] = { { TEXT("FireBall04"), 1.0 }, { TEXT("FireBall02"), 1.0 }, { TEXT("Flame03_hollow"), 128.0 / 240.0 }, { TEXT("Flame02"), 148.0 / 256.0 } };
	/** Một lớp hạt của kiểu 7. Mode: 0 xoay tự do bị xé theo hướng quét, 1 kéo đuôi. */
	struct FLayer { int32 Tex; double N, H, Life; int32 Mode; double Hep, Rise, Ra, Rb, Bay, Nong; };
	constexpr FLayer Layers[] = {
		{ 0, 16, 150, 0.95, 0, 0.55, 85, -0.50, 0.15, 60, 0.70 },
		{ 1, 44, 130, 1.15, 0, 0.50, 70, -0.70, 0.15, 100, 0.80 },
		{ 2, 95, 165, 1.10, 1, 0.50, 40, -0.85, 0.18, 140, 0.95 },
		{ 1, 110, 185, 0.95, 1, 0.25, 26, -0.75, 0.18, 180, 1.05 },
		{ 3, 60, 175, 0.70, 1, 0.40, 14, -0.50, 0.12, 190, 1.00 } };
	struct FAuraLayer { int32 Tex; double N, H, Life, Hep, Nong, Ra; };
	constexpr FAuraLayer AuraLayers[] = { { 1, 50, 62, 0.38, 0.21, 0.80, 11 }, { 2, 62, 70, 0.44, 0.28, 0.80, 16 }, { 3, 40, 56, 0.34, 0.26, 0.86, 6 } };
	constexpr double MockF = 834.07; // tiêu cự của máy quay lúc dựng mockup (góc 75 độ, khung 1280)

	double Rnd(double I, double J) { const double X = FMath::Sin(I * 127.1 + J * 311.7) * 43758.5453; return X - FMath::FloorToDouble(X); }
	double Mix(double A, double B, double T) { return A + (B - A) * T; }
	double Sm(double A, double B, double X) { X = FMath::Clamp((X - A) / (B - A), 0.0, 1.0); return X * X * (3.0 - 2.0 * X); }
}

struct FDVKFireSim::FCam
{
	FVector O, X, Y, Z;
	double F, Cx, Cy;
	/** x, y điểm ảnh ảo; z độ sâu; w khoảng cách tới camera. */
	FVector4 See(const FVector& P) const { const FVector D = P - O; const double Dz = D | X, S = F / FMath::Max(Dz, 40.0); return FVector4(Cx + S * (D | Y), Cy - S * (D | Z), Dz, D.Size()); }
};

struct FDVKFireSim::FNode { double U, Bx, By, Tx, Ty, Far, Back, Fs, Dep; };

struct FDVKFireSim::FOut
{
	FDVKFireFrame& F;
	FCam Cam;
	double Px; // tỉ lệ điểm ảnh so với mockup
	const TArray<TObjectPtr<UTexture2D>>& Tex;
	void Quad(const FVector2D* P, const FVector4f* A, const FVector4f& B, double Depth, double Back)
	{
		for (const int32 I : { 0, 1, 2, 2, 1, 3 }) { F.Verts.Add({ A[I], B, FVector2f(P[I]), (float)Depth, (float)Back }); }
	}
	/** Tấm lửa: tâm, trục dọc (ux, uy), chiều cao H, rộng W, lệch gốc B0. */
	void Flame(double X, double Y, double Ux, double Uy, double H, double W, double B0, double Frame, bool bFlip, double Er, double Ga, double Hot, double Depth, double Back)
	{
		FVector2D P[4]; FVector4f A[4];
		const double F0 = FMath::FloorToDouble(Frame);
		const auto Uv = [bFlip](double N, double Cx, double Cy) { return FVector2D((FMath::Fmod(N, 8.0) + (bFlip ? 1.0 - Cx : Cx)) / 8.0 * 0.996 + 0.002, (FMath::FloorToDouble(N / 8.0) + 1.0 - Cy) / 8.0); };
		for (int32 I = 0; I < 4; ++I)
		{
			const double Cx = I & 1, Cy = I >> 1;
			P[I] = FVector2D(X - Uy * (Cx - 0.5) * W + Ux * (Cy + B0) * H, Y + Ux * (Cx - 0.5) * W + Uy * (Cy + B0) * H);
			const FVector2D U0 = Uv(F0, Cx, Cy), U1 = Uv(F0 + 1.0, Cx, Cy);
			A[I] = FVector4f(U0.X, U0.Y, U1.X, U1.Y);
		}
		Quad(P, A, FVector4f(Frame - F0, Er, Ga, Hot), Depth, Back);
	}
	/** Tàn lửa: hạt dài theo hướng bay. */
	void Spark(double X, double Y, double Ex, double Ey, double Hl, double W, double Bright, double Depth, double Back)
	{
		FVector2D P[4]; FVector4f A[4];
		for (int32 I = 0; I < 4; ++I)
		{
			const double Cx = I & 1, Cy = I >> 1;
			P[I] = FVector2D(X + Ex * (Cx - 0.5) * 2.0 * Hl - Ey * (Cy - 0.5) * 2.0 * W, Y + Ey * (Cx - 0.5) * 2.0 * Hl + Ex * (Cy - 0.5) * 2.0 * W);
			A[I] = FVector4f(Cx, Cy, 0, 0);
		}
		Quad(P, A, FVector4f(Bright, 0, 0, 0), Depth, Back);
	}
	int32 Begin() const { return F.Verts.Num(); }
	void End(int32 From, UTexture2D* T) { if (F.Verts.Num() > From) { F.Draws.Add({ From, F.Verts.Num() - From, T }); } }
};

FDVKFireSim::FDVKFireSim(AActor* InOwner, UMeshComponent* Weapon, const FDVKFireLook& InLook) : K(InOwner), Look(InLook)
{
	int32 N = 0;
	for (const FAtlas& A : Atlas) { UTexture2D* T = LoadObject<UTexture2D>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/FX/Lua/T_Lua_%s.T_Lua_%s"), A.Name, A.Name)); Tex.Add(T); N += T ? 1 : 0; }
	View = FSceneViewExtensions::NewExtension<FDVKFireView>(K->GetWorld());
	View->Build.BindRaw(this, &FDVKFireSim::Build);
	// Đánh dấu người (1) và vũ khí (2) để lửa sau lưng bị thân che, và chỉ lưỡi đỏ lên.
	K->ForEachComponent<UMeshComponent>(false, [Weapon](UMeshComponent* C)
	{
		if (!C->IsA<USkeletalMeshComponent>() && !C->IsA<UStaticMeshComponent>()) { return; }
		C->SetCustomDepthStencilValue(C == Weapon ? 2 : 1);
		C->SetRenderCustomDepth(true);
	});
	UE_LOG(LogDVKFire, Display, TEXT("Lua kieu 7: anh %d/4"), N);
}

FDVKFireSim::~FDVKFireSim() { if (View) { View->Build.Unbind(); } }
void FDVKFireSim::AddReferencedObjects(FReferenceCollector& C) { C.AddReferencedObjects(Tex); }
bool FDVKFireSim::IsReady() const { for (const auto& T : Tex) { if (!T) { return false; } } return true; }

void FDVKFireSim::Tick(float Dt, const FVector& Base, const FVector& Tip)
{
	Time += Dt;
	FlowRate = FMath::Lerp(Or(CNhip, Look.IdleRate), 1.f, FMath::Min(1.f, 2.f * Hot(Time, 16.f, 58.f)));
	Flow += Dt * FlowRate;
	Past.Add({ Time, Base, Tip });
	int32 Old = 0;
	while (Old + 2 < Past.Num() && Past[Old + 1].T < Time - 1.4f) { ++Old; }
	Past.RemoveAt(0, Old);
	for (FStroke& S : Strokes)
	{
		const float Last = S.S.Last().Y;
		if (Last >= 1.f) { continue; }
		// Đâm: ngọn lửa phóng theo giờ riêng. Vòng: khép kín trong ba khung cuối.
		if (S.D.Shape == EDVKStrikeShape::Lance) { S.S.Add({ Time, FMath::Min(1.f, FMath::Pow(((Time - S.T0) * 60.f + 0.4f) / 7.f, 1.1f)) }); }
		else if (S.D.Shape == EDVKStrikeShape::Ring && S.T90 >= 0.f) { S.S.Add({ Time, FMath::Clamp(0.9f + 0.1f * (Time - S.T90) * 20.f, Last, 1.f) }); }
		else if (S.bDone) { S.S.Add({ Time, 1.f }); }
	}
	Strokes.RemoveAll([this](const FStroke& S) { return Time - S.T0 > 3.f; });
	Heats.RemoveAll([this](const FHeat& H) { return Time - H.T0 > 2.8f || Time - H.Cut > 1.f; });
}

void FDVKFireSim::Warm(const FDVKElementStrike& D, float Left)
{
	if (FHeat* H = Heats.Num() && Heats.Last().bLive ? &Heats.Last() : nullptr) { if (H->Id == D.Id) { H->T0 = Time + Left; return; } H->bLive = false; H->Cut = Time; }
	Heats.Add({ D.Id, D.Heat, Time + Left, FMath::Max(Time, Time + Left - 20.f / 60.f), 1.0e9f, true });
}

void FDVKFireSim::Cancel()
{
	if (Heats.Num() && Heats.Last().bLive) { Heats.Last().bLive = false; Heats.Last().Cut = Time; }
	if (Strokes.Num()) { Strokes.Last().bDone = true; }
}

void FDVKFireSim::Sweep(const FDVKElementStrike& D, bool bNew, float U, TArray<FPoint>&& Path)
{
	if (Path.Num() < 3) { return; }
	if (bNew)
	{
		if (Strokes.Num()) { Strokes.Last().bDone = true; }
		FStroke& N = Strokes.AddDefaulted_GetRef();
		N.D = D; N.T0 = Time; N.S.Add({ Time - 0.002f, 0.f });
		if (Heats.Num() && Heats.Last().bLive && Heats.Last().Id == D.Id) { Heats.Last().T0 = Time; Heats.Last().bLive = false; }
		else { Heats.Add({ D.Id, D.Heat, Time, Time - 0.12f, 1.0e9f, false }); }
	}
	if (!Strokes.Num()) { return; }
	FStroke& S = Strokes.Last();
	S.C = K->GetActorLocation(); S.Fw = K->GetActorForwardVector();
	S.bDone = U >= 1.f;
	if (D.Shape == EDVKStrikeShape::Ring) // vòng tròn nghiêng quanh người: trước cao, sau thấp
	{
		const double R = D.Radius, Goc = D.Arc, Cao = D.Up, Ngh = D.Tilt, Day = D.Thick;
		double Sum = 0.0;
		for (int32 I = 1; I < Path.Num(); ++I) { const FVector A = Path[I - 1].T - S.C, B = Path[I].T - S.C; Sum += FMath::Atan2(A.X * B.Y - A.Y * B.X, A.X * B.X + A.Y * B.Y); }
		const FVector D0 = Path[0].T - S.C;
		const double A0 = FMath::Atan2(D0.Y, D0.X), Fa = FMath::Atan2(S.Fw.Y, S.Fw.X), Dir = Sum < 0.0 ? -1.0 : 1.0;
		S.W.Reset();
		for (int32 I = 0; I <= 40; ++I)
		{
			const double V = I / 40.0, G = A0 + Dir * FMath::DegreesToRadians(Goc) * V, Up = Ngh * FMath::Cos(G - Fa);
			const FVector H(FMath::Cos(G), FMath::Sin(G), 0.0);
			S.W.Add({ (float)V, S.C + H * (R - Day) + FVector(0, 0, Cao + Up - Up * Day / R), S.C + H * R + FVector(0, 0, Cao + Up) });
		}
	}
	else { S.W = MoveTemp(Path); }
	if (D.Shape == EDVKStrikeShape::Lance) { return; }
	if (D.Shape == EDVKStrikeShape::Ring && U >= 0.9f) { if (S.T90 < 0.f) { S.T90 = Time; } }
	else if (U > S.S.Last().Y && S.T90 < 0.f) { S.S.Add({ Time, U }); }
}

FVector FDVKFireSim::Blade(float T, float U) const
{
	int32 I = Past.Num() - 1;
	while (I > 0 && Past[I - 1].T > T) { --I; }
	const FPast& B = Past[I]; const FPast& A = Past[FMath::Max(0, I - 1)];
	const double W = B.T > A.T ? FMath::Clamp((T - A.T) / (B.T - A.T), 0.f, 1.f) : 1.0;
	return FMath::Lerp(FMath::Lerp(A.B, A.P, (double)U), FMath::Lerp(B.B, B.P, (double)U), W);
}

void FDVKFireSim::Kick() { KickAt = Time; KickPower = Or(CGiat, Look.Kick); }
float FDVKFireSim::SpreadTime() const { return Or(CLan, Look.Spread); }

float FDVKFireSim::Front(float T) const
{
	return bIdle ? 1.02f - 1.14f * FMath::Max(0.f, T - IdleAt) / FMath::Max(0.1f, SpreadTime()) : IdleOff;
}

float FDVKFireSim::Lit(float T, float U) const
{
	const float X = Front(T);
	return Sm(X, X + 0.1, U) * (bIdle ? 1.0 : 1.0 - Sm(IdleAt, IdleAt + 0.6, T));
}

float FDVKFireSim::Hot(float T, float Ra, float Rb) const
{
	double M = 0.0;
	for (const FHeat& H : Heats)
	{
		const double Up = Sm(H.From, FMath::Max(H.From + 0.02f, H.T0 + 0.05f), T), Off = T > H.Cut ? 1.0 - Sm(H.Cut, H.Cut + 0.3f, T) : 1.0;
		M = FMath::Max(M, H.Heat * Up * Off * (1.0 - Sm(H.T0 + Ra / 60.f, H.T0 + Rb / 60.f, T)));
	}
	return M;
}

/** Lúc lưỡi kiếm đi qua điểm U của đường chém. */
float FDVKFireSim::Reach(const FStroke& S, float U)
{
	for (int32 I = 1; I < S.S.Num(); ++I) { const FVector2f A = S.S[I - 1], B = S.S[I]; if (B.Y >= U) { return B.Y > A.Y ? FMath::Lerp(A.X, B.X, FMath::Clamp((U - A.Y) / (B.Y - A.Y), 0.f, 1.f)) : A.X; } }
	return S.S.Last().X;
}

void FDVKFireSim::DrawStroke(FOut& O, const FStroke& S) const
{
	const double Now = S.S.Last().Y, Pw = S.D.Force, Day = Or(CDay, Look.Thick), Lg = Or(CLuong, Look.Amount), Co = Or(CCo, Look.Size), Lau = Or(CLau, Look.Last), Body = O.Cam.See(S.C).Z;
	if (Now <= 0.0) { return; }
	const bool bDam = S.D.Shape == EDVKStrikeShape::Lance;
	TArray<FPoint> Lance;
	const TArray<FPoint>* W = &S.W;
	if (bDam) // ngọn lửa thẳng theo hướng kiếm lúc đâm hết cỡ
	{
		const FVector B = S.W.Last().B, D = (S.W.Last().T - B).GetSafeNormal();
		for (int32 I = 0; I < 25; ++I)
		{
			const double U = I / 24.0; const FVector P = B + D * (-S.D.Back + S.D.Length * U), Sd = FVector::CrossProduct(D, P - O.Cam.O).GetSafeNormal();
			const double R = S.D.Half * (0.35 + 0.65 * FMath::Pow(FMath::Max(0.0, FMath::Sin(PI * FMath::Min(1.0, FMath::Pow(U, 0.6) * 0.95 + 0.05))), 0.8));
			Lance.Add({ (float)U, P - Sd * R, P + Sd * R });
		}
		W = &Lance;
	}
	TArray<FNode> P;
	const int32 Num = W->Num();
	const auto Mid = [&](int32 I) { const FPoint& Q = (*W)[I]; return bDam ? (Q.B + Q.T) * 0.5 : Q.T; };
	for (int32 I = 0; I < Num; ++I)
	{
		const FVector M0 = Mid(FMath::Max(0, I - 1)), M1 = Mid(FMath::Min(Num - 1, I + 1));
		const FVector4 B = O.Cam.See((*W)[I].B), T = O.Cam.See((*W)[I].T), M = O.Cam.See(Mid(I)), A = O.Cam.See(M0), Z = O.Cam.See(M1);
		const double Len = FMath::Max(0.01, (M1 - M0).Size());
		const auto Cl = [](double V) { return FMath::Clamp(V, -2500.0, 3800.0); };
		P.Add({ (*W)[I].U, Cl(B.X), Cl(B.Y), Cl(T.X), Cl(T.Y), FMath::Max(M.W, 110.0), M.Z > Body + (bDam ? -40.0 : 6.0) ? 1.0 : 0.0,
			FMath::Min(1.0, FMath::Sqrt(FMath::Square(Z.X - A.X) + FMath::Square(Z.Y - A.Y)) / (Len * 640.0 * O.Px / FMath::Max(M.Z, 60.0))), M.Z });
	}
	struct FAt { FNode P; double Tx, Ty; };
	const auto Get = [&P](double U) -> FAt
	{
		int32 I = 1; while (I < P.Num() - 1 && P[I].U < U) { ++I; }
		const FNode& A = P[I - 1]; const FNode& B = P[I];
		const double V = FMath::Clamp((U - A.U) / FMath::Max(1e-6, B.U - A.U), 0.0, 1.0), Tx = B.Tx - A.Tx, Ty = B.Ty - A.Ty, L = FMath::Max(1e-3, FMath::Sqrt(Tx * Tx + Ty * Ty));
		return { { Mix(A.U, B.U, V), Mix(A.Bx, B.Bx, V), Mix(A.By, B.By, V), Mix(A.Tx, B.Tx, V), Mix(A.Ty, B.Ty, V), Mix(A.Far, B.Far, V), Mix(A.Back, B.Back, V), Mix(A.Fs, B.Fs, V), Mix(A.Dep, B.Dep, V) }, Tx / L, Ty / L };
	};
	double L2 = 0.0;
	for (int32 I = 1; I < P.Num(); ++I) { L2 += FMath::Sqrt(FMath::Square(P[I].Tx - P[I - 1].Tx) + FMath::Square(P[I].Ty - P[I - 1].Ty)) * P[I].Far / (640.0 * O.Px); }
	const double Dd = FMath::Max(bDam ? 0.5 : 0.3, FMath::Min(1.1, L2 / 620.0)), Force = 0.8 + 0.3 * Pw;
	for (int32 Si = 0; Si < (int32)UE_ARRAY_COUNT(Layers); ++Si)
	{
		const FLayer& A = Layers[Si];
		const int32 From = O.Begin(), N = FMath::RoundToInt(A.N * Lg * (0.7 + 0.45 * Pw) * Dd);
		for (int32 I = 0; I < N; ++I)
		{
			const double U = (I + Rnd(I, Si + 1)) / N;
			if (U > Now) { continue; }
			const double Age = Time - Reach(S, U), Life = A.Life * Lau * (0.7 + 0.6 * Rnd(I, Si + 9)) * Force, G = Age / Life;
			if (G < 0.0 || G >= 1.0) { continue; }
			const FAt Q = Get(U); const FNode& p = Q.P;
			const double Px = 640.0 * O.Px / p.Far, Rr = bDam ? 0.5 + (Rnd(I, Si + 3) - 0.5) * (0.5 + 0.7 * Day) : Mix(A.Ra, A.Rb, Rnd(I, Si + 3)) * (0.35 + 0.87 * Day);
			const double Kb = A.Bay * Px * p.Fs * (bDam ? 0.55 : 1.0) * (1.0 - FMath::Exp(-3.0 * G)) * (0.5 + 0.8 * Rnd(I, Si + 4)), Out = bDam ? 0.0 : 0.22 * G;
			const double X = Mix(p.Tx, p.Bx, Rr) + Q.Tx * Kb + (p.Tx - p.Bx) * Out, Y = Mix(p.Ty, p.By, Rr) + Q.Ty * Kb + (p.Ty - p.By) * Out - A.Rise * Px * G * G * 1.4 * (bDam ? 0.3 : 1.0);
			const FAt Q0 = Get(FMath::Max(0.0, U - 0.09));
			const double Cg = Mix(0.5, 1.0, Sm(0.35, 0.97, Q0.Tx * Q.Tx + Q0.Ty * Q.Ty)), Big = A.H * Cg * Co * Px * (0.7 + 0.6 * Rnd(I, Si + 5)) * Force * Mix(0.55, 1.1, FMath::Sqrt(G));
			const double H = Big * Mix(bDam ? 0.2 : 0.38, 1.0, p.Fs), Wd = Big * Atlas[A.Tex].Wh * A.Hep * 1.15 * Mix(1.25, 1.0, p.Fs) * (bDam ? 0.46 : 1.0);
			const double Oo = (Rnd(I, Si + 7) - 0.5) * (A.Mode ? 0.42 : 1.3);
			FVector2D V(-Q.Tx * FMath::Cos(Oo) + Q.Ty * FMath::Sin(Oo), -Q.Ty * FMath::Cos(Oo) - Q.Tx * FMath::Sin(Oo) - (A.Mode ? 0.35 : 0.3) * G);
			V.Normalize();
			if (bDam) { V = FVector2D(-V.X, -V.Y - 0.7 * G); V.Normalize(); }
			const double Fr = FMath::Fmod(Rnd(I, Si + 11) * 28.0 + Age * 30.0, 62.0), Er = Sm(0.08, 0.87, G) * Mix(0.74, 1.02, Rnd(I, Si + 15)), Ga = Sm(0.0, 0.08, G) * (1.0 - Sm(0.75, 1.0, G));
			O.Flame(X, Y, V.X, V.Y, H, Wd, A.Mode ? -0.35 : -0.5, Fr, A.Mode && Rnd(I, Si + 13) < 0.5, Er, Ga, A.Nong * Mix(1.15, 0.93, Sm(0.1, 0.9, G)) * Mix(0.8, 1.12, Rnd(I, Si + 16)), p.Dep, p.Back > 0.5 ? 1.0 : 0.0);
		}
		O.End(From, O.Tex[A.Tex]);
	}
	const int32 From = O.Begin();
	for (int32 I = 0; I < 280.0 * Pw * Lg; ++I)
	{
		const double U = Rnd(I, 21), Life = 0.45 + 1.1 * Rnd(I, 22);
		if (U > Now || (bDam && I % 5 > 1)) { continue; }
		const double Age = Time - Reach(S, U) - 0.12 * Rnd(I, 27);
		if (Age < 0.0 || Age > Life) { continue; }
		const FAt Q = Get(U); const FNode& p = Q.P;
		const double Px = 640.0 * O.Px / p.Far, V = (80.0 + 620.0 * FMath::Square(Rnd(I, 23))) * Px, Go = (Rnd(I, 24) - 0.5) * (bDam ? 1.1 : 2.4), Dx = Q.Tx * FMath::Cos(Go) - Q.Ty * FMath::Sin(Go), Dy = Q.Ty * FMath::Cos(Go) + Q.Tx * FMath::Sin(Go);
		const double Wt = bDam ? Rnd(I, 28) : Mix(-1.1, 0.3, Rnd(I, 28)), Ox = (p.Bx - p.Tx) * Wt + (Rnd(I, 29) - 0.5) * 70.0 * Px, Oy = (p.By - p.Ty) * Wt + (Rnd(I, 30) - 0.5) * 70.0 * Px;
		const auto Pos = [&](double A) { const double Kk = (1.0 - FMath::Exp(-2.6 * A)) / 2.6; return FVector2D(p.Tx + Ox + Dx * V * Kk + FMath::Sin(A * 7.0 + I) * 9.0 * Px * A, p.Ty + Oy + Dy * V * Kk + (70.0 * A * A - 60.0 * A * Rnd(I, 25)) * Px); };
		const FVector2D A = Pos(Age), E = (Pos(Age + 0.012) - A).GetSafeNormal();
		const double Wd = FMath::Min(2.6, (0.55 + 0.75 * FMath::Square(Rnd(I, 26))) * Px + 0.75);
		O.Spark(A.X, A.Y, E.X, E.Y, Wd * (2.2 + 7.0 * Rnd(I, 31) * (1.0 - Age / Life)), Wd, (1.0 - Age / Life) * (0.7 + 0.3 * FMath::Sin(Age * 40.0 + I)), p.Dep, p.Back > 0.5 ? 1.0 : 0.0);
	}
	O.End(From, nullptr);
}

void FDVKFireSim::DrawAura(FOut& O) const
{
	const double Lg = Or(CAura, Look.Aura), Co = Or(CCoAura, Look.AuraSize), Idle = Or(CIdleAura, Look.IdleAura), Body = O.Cam.See(K->GetActorLocation()).Z;
	if (Lg <= 0.0) { return; }
	for (int32 Si = 0; Si < (int32)UE_ARRAY_COUNT(AuraLayers); ++Si)
	{
		const FAuraLayer& S = AuraLayers[Si];
		const int32 From = O.Begin(), N = FMath::RoundToInt(S.N * Lg);
		for (int32 I = 0; I < N; ++I)
		{
			const double Life = S.Life * (0.7 + 0.6 * Rnd(I, Si + 41)), Ph = Flow / Life + Rnd(I, Si + 42) * 7.0, Cy = FMath::FloorToDouble(Ph), G = Ph - Cy, J = I + Cy * 131.7, Tb = Time - G * Life / FlowRate, U = 0.04 + FMath::Fmod(0.92 * (I + Rnd(J, Si + 44)) / N, 1.0);
			// Đường cháy đi tới đâu thì lửa bốc lên tới đó, mạnh hơn một chút ngay tại đường cháy.
			const double Fr = (U - Front(Tb) - 0.04) / 0.06, E = FMath::Max(Hot(Tb, 16.f, 58.f), Lit(Tb, U) * (U < 0.1 ? 0.0 : 1.0) * (Idle + (bIdle ? 0.35 * FMath::Exp(-Fr * Fr) : 0.0)));
			if (E < 0.05 || Rnd(J, Si + 43) > E * 1.6) { continue; }
			const FVector Pn = Blade(Time, U), D = Blade(Tb, U) - Pn;
			const double Cl = 0.35 * G, Gh = FMath::Min(1.0, 8.0 / (FMath::Max(1e-3, D.Size()) * Cl + 0.01));
			FVector4 P = O.Cam.See(Pn + D * (Cl * Gh)); const FVector4 Q = O.Cam.See(Pn), Q1 = O.Cam.See(Blade(Time, U + 0.1)), V0 = O.Cam.See(Blade(Time - 2.f / 60.f, U));
			const double Px = O.Cam.F / FMath::Max(P.Z, 40.0);
			double Tx = Q1.X - Q.X, Ty = Q1.Y - Q.Y; const double Tl = FMath::Max(1e-3, FMath::Sqrt(Tx * Tx + Ty * Ty)), Fs = Mix(0.42, 1.0, FMath::Min(1.0, Tl / (10.7 * Px)));
			Tx /= Tl; Ty /= Tl; if (Ty + (Rnd(J, Si + 50) - 0.5) * 0.6 > 0.45) { Tx = -Tx; Ty = -Ty; }
			// Dạt ngược hướng vung, cộng lực nổi; chỉ lấy phần vuông góc với lưỡi.
			double Sx = (V0.X - Q.X) / Px / 26.0, Sy = (V0.Y - Q.Y) / Px / 26.0 - 0.42; const double Kk = Sx * Tx + Sy * Ty; Sx -= Kk * Tx; Sy -= Kk * Ty;
			const double Sl = FMath::Sqrt(Sx * Sx + Sy * Sy), Sk = FMath::Min(1.0, Sl) / FMath::Max(1e-6, Sl); Sx *= Sk; Sy *= Sk;
			const double Oo = (Rnd(J, Si + 45) - 0.5) * 0.34, Go = 0.12 + 0.5 * G;
			const FVector2D V = FVector2D(Tx + Sx * Go - Ty * Oo, Ty + Sy * Go + Tx * Oo).GetSafeNormal();
			const double Le = S.Ra * Co * Px * FMath::Pow(G, 1.2) * (0.3 + Rnd(J, Si + 51)), Lx = (Rnd(J, Si + 52) - 0.5) * 7.0 * Co * Px;
			P.X += Sx * Le - Ty * Lx; P.Y += Sy * Le + Tx * Lx;
			const double Sz = Co * Px * Fs * (0.65 + 0.6 * Rnd(J, Si + 46)) * (0.6 + 0.45 * E) * Mix(0.7, 1.08, FMath::Sqrt(G)), H = S.H * Sz;
			O.Flame(P.X, P.Y, V.X, V.Y, H, H * Atlas[S.Tex].Wh * S.Hep * 1.25, -0.45, FMath::Fmod(Rnd(J, Si + 47) * 28.0 + G * Life * 30.0, 62.0), false, 0.10 + Sm(0.05, 0.95, G) * Mix(0.66, 0.9, Rnd(J, Si + 53)),
				Sm(0.0, 0.12, G) * (1.0 - Sm(0.78, 1.0, G)), S.Nong * Mix(1.1, 0.86, G) * Mix(0.86, 1.08, Rnd(J, Si + 49)) * Mix(0.86, 1.05, FMath::Min(1.0, E)), Q.Z, Q.Z > Body + 6.0 ? 3.0 : 2.0);
		}
		O.End(From, O.Tex[S.Tex]);
	}
	// Tàn lửa rơi khỏi lưỡi.
	const int32 From = O.Begin();
	for (int32 I = 0; I < 26.0 * Lg; ++I)
	{
		const double Life = 0.45 + 0.6 * Rnd(I, 61), Ph = Flow / Life + Rnd(I, 62) * 5.0, Cy = FMath::FloorToDouble(Ph), G = Ph - Cy, J = I + Cy * 97.3, Ag = G * Life, Tb = Time - Ag / FlowRate, U = 0.1 + 0.9 * Rnd(J, 64);
		if (Rnd(J, 63) > FMath::Max(Hot(Tb, 12.f, 50.f) * 0.9, Lit(Tb, U) * Idle * 0.45)) { continue; }
		const FVector P0 = Blade(Tb, U), Vel = (P0 - Blade(Tb - 1.f / 60.f, U)) * 13.2 + FVector(Rnd(J, 65) - 0.5, Rnd(J, 66) - 0.5, Rnd(J, 67) - 0.5) * 70.0;
		const auto Pos = [&](double A) { return O.Cam.See(P0 + Vel * ((1.0 - FMath::Exp(-3.0 * A)) / 3.0) + FVector(FMath::Sin(A * 8.0 + J) * 3.0 * A, FMath::Sin(A * 8.0 + J + 1.0) * 3.0 * A, 45.0 * A * Rnd(J, 69) - 75.0 * A * A)); };
		const FVector4 A = Pos(Ag), B = Pos(Ag + 0.012); const FVector2D E = FVector2D(B.X - A.X, B.Y - A.Y).GetSafeNormal();
		const double Wd = FMath::Min(2.2, (0.4 + 0.5 * FMath::Square(Rnd(J, 70))) * O.Cam.F / FMath::Max(A.Z, 40.0) + 0.6);
		O.Spark(A.X, A.Y, E.X, E.Y, Wd * (1.6 + 4.0 * Rnd(J, 71) * (1.0 - G)), Wd, (1.0 - G) * (0.75 + 0.25 * FMath::Sin(Ag * 40.0 + J)), A.Z, A.Z > Body + 6.0 ? 3.0 : 2.0);
	}
	O.End(From, nullptr);
}

bool FDVKFireSim::Build(const FSceneView& V, FDVKFireFrame& F)
{
	if (!Past.Num() || !IsReady()) { return false; }
	const float Nk = Hot(Time, 30.f, 98.f) * Or(CNung, Look.Heat), Ks = Time - KickAt;
	const bool bKick = KickPower > 0.f && Ks >= 0.f && Ks < 0.7f;
	const float Fade = bIdle ? 1.f : 1.f - Sm(IdleAt, IdleAt + 0.6, Time), Fx = Front(Time);
	const bool bBurn = IdleAt >= 0.f && (bIdle || Time - IdleAt < 1.5f);
	if (!Strokes.Num() && Nk < 0.01f && !bKick && !bBurn && Hot(Time - 1.f, 12.f, 50.f) <= 0.f) { return false; }
	const FIntRect R = V.UnscaledViewRect;
	F.Size = FVector2f(720.f * R.Width() / FMath::Max(1, R.Height()), 720.f);
	F.Time = FMath::Fmod(Time, 600.f); F.Heat = Nk; F.Halo = Or(CQuang, Look.Halo);
	if (bBurn) { F.Burn = FVector4f(Or(CIdleNung, Look.IdleHeat) * Fade, FMath::Max(Fx, -1.f), 0.55f * Fade * (bIdle ? Sm(-0.12, 0.0, Fx) : 0.f), 0.f); }
	F.Burn.W = FMath::Fmod(Flow, 600.f); F.Dim = CToi.GetValueOnGameThread();
	const FRotationMatrix M(V.ViewRotation);
	FOut O{ F, FCam{ V.ViewLocation, M.GetScaledAxis(EAxis::X), M.GetScaledAxis(EAxis::Y), M.GetScaledAxis(EAxis::Z), F.Size.X * 0.5 * V.ViewMatrices.GetProjectionMatrix().M[0][0], F.Size.X * 0.5, 360.0 }, 1.0, Tex };
	O.Px = O.Cam.F / MockF;
	F.Verts.Reserve(9000);
	for (const FStroke& S : Strokes) { DrawStroke(O, S); }
	DrawAura(O);
	const FVector4 B = O.Cam.See(Past.Last().B), T = O.Cam.See(Past.Last().P);
	F.Blade = FVector4f(B.X, B.Y, T.X, T.Y);
	F.BladePx = O.Cam.F * 0.5 * (1.0 / FMath::Max(B.Z, 40.0) + 1.0 / FMath::Max(T.Z, 40.0));
	if (bKick)
	{
		const float P = KickPower, E = P * FMath::Exp(-6.5f * Ks), Z = 1.012f + 0.03f * E + (P > 1.f ? 0.01f * (P - 1.f) : 0.f);
		F.Zoom = 1.f + (Z - 1.f) * FMath::Min(1.f, E * 3.f);
		const float Lim = 0.5f * (F.Zoom - 1.f);
		F.Shift.X = FMath::Clamp(9.f / 1280.f * E * FMath::Sin(Ks * 92.f + 0.6f), -Lim, Lim); F.Shift.Y = FMath::Clamp(7.f / 720.f * E * FMath::Sin(Ks * 117.f + 1.9f), -Lim, Lim);
	}
	static const bool bBam = FParse::Param(FCommandLine::Get(), TEXT("DVKFXBam"));
	if (bBam)
	{
		double Sum = 0.0;
		for (const FDVKFireVert& W : F.Verts) { Sum += FMath::Abs(W.P.X) + FMath::Abs(W.P.Y) + W.B.Y + W.B.Z + W.B.W + W.Back; }
		UE_LOG(LogDVKFire, Display, TEXT("BAM lua|%llu|%d|%08x|%.3f|%.5f %.5f %.5f|%.4f %.4f %.4f|%.6f %.6f %.6f|%.2f %.2f %.2f %.2f %.4f"), GFrameCounter, F.Verts.Num(), FCrc::MemCrc32(F.Verts.GetData(), F.Verts.Num() * sizeof(FDVKFireVert)), Sum,
			F.Heat, F.Halo, F.Dim, F.Burn.X, F.Burn.Y, F.Burn.Z, F.Zoom, F.Shift.X, F.Shift.Y, F.Blade.X, F.Blade.Y, F.Blade.Z, F.Blade.W, F.BladePx);
	}
	return true;
}
