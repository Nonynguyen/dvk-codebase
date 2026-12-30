#include "DVKFauna.h"
#include "DVKKnight.h"
#include "DVKWorldActors.h"
#include "DaoVongKiem.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Components/SceneComponent.h"
#include "Engine/HitResult.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "HAL/PlatformTime.h"
#include "Kismet/GameplayStatics.h"
#include "Misc/CommandLine.h"
#include "Misc/Parse.h"
#include "Sound/SoundAttenuation.h"
#include "Sound/SoundBase.h"

namespace
{
	struct FThuLoai { float Toc, Gia, NhipCanh, TamXa, Nang; };
	// tốc độ bay cm/s, gia tốc cm/s2, nhịp cánh Hz, tắt khi mắt xa hơn (cm, tính từ mép vòng lượn), tâm thân cao hơn chỗ bám (cm; dơi treo thì thấp hơn)
	const FThuLoai ThuBang[4] = { { 820.f, 1100.f, 4.2f, 25000.f, 18.f }, { 900.f, 600.f, 2.6f, 40000.f, 22.f }, { 0.f, 0.f, 7.f, 4000.f, 0.f }, { 560.f, 2000.f, 8.5f, 9000.f, -7.f } };
	const FThuLoai& ThuLoai(EDVKThu L) { return ThuBang[(int32)L]; }
	constexpr float ThuChuotBo = 55.f, ThuChuotChay = 280.f;
	float ThuMuot(float X) { X = FMath::Clamp(X, 0.f, 1.f); return X * X * (3.f - 2.f * X); }
	void ThuNapAm(TArray<TObjectPtr<USoundBase>>& Bo, const TCHAR* Ten, int32 N)
	{
		for (int32 I = 1; I <= N; ++I)
		{
			const FString S = FString::Printf(TEXT("%s_%02d"), Ten, I);
			if (USoundBase* A = LoadObject<USoundBase>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Audio/%s.%s"), *S, *S), nullptr, LOAD_NoWarn | LOAD_Quiet)) { Bo.Add(A); }
		}
	}
	USoundAttenuation* ThuTaoGiam(UObject* O, float Trong, float Tat)
	{
		USoundAttenuation* A = NewObject<USoundAttenuation>(O);
		A->Attenuation.bAttenuate = true;
		A->Attenuation.bSpatialize = true;
		A->Attenuation.DistanceAlgorithm = EAttenuationDistanceModel::NaturalSound;
		A->Attenuation.AttenuationShape = EAttenuationShape::Sphere;
		A->Attenuation.AttenuationShapeExtents = FVector(Trong, 0.f, 0.f);
		A->Attenuation.FalloffDistance = Tat;
		return A;
	}
}

ADVKFauna::ADVKFauna()
{
	PrimaryActorTick.bCanEverTick = true;
	USceneComponent* Goc = CreateDefaultSubobject<USceneComponent>(TEXT("Goc"));
	Goc->SetMobility(EComponentMobility::Movable);
	RootComponent = Goc;
}

int32 ADVKFauna::HinhDau(EDVKThu L) { return L == EDVKThu::Qua ? QuaDau : L == EDVKThu::MongBien ? MongDau : L == EDVKThu::Doi ? DoiTreo : HChuot; }
int32 ADVKFauna::HinhBay(EDVKThu L) { return L == EDVKThu::Qua ? QuaBay : L == EDVKThu::MongBien ? MongBay : L == EDVKThu::Doi ? DoiBay : HChuot; }

bool ADVKFauna::Tia(const FVector& A, const FVector& E, FHitResult& H) const
{
	return GetWorld()->LineTraceSingleByObjectType(H, A, E, FCollisionObjectQueryParams(ECC_WorldStatic), TiaP);
}

bool ADVKFauna::Doa(const FVector& P, float Gan) const
{
	return (bCoNguoi && FVector::DistSquared(P, Nguoi) < FMath::Square(Gan)) || (bChem && FVector::DistSquared(P, ChoChem) < FMath::Square(GanChem));
}

void ADVKFauna::BeginPlay()
{
	Super::BeginPlay();
	if (FParse::Param(FCommandLine::Get(), TEXT("DVKKhongThu")))
	{
		UE_LOG(LogDVK, Display, TEXT("Dong vat: tat bang -DVKKhongThu"));
		SetActorTickEnabled(false);
		return;
	}
	Rnd.Initialize(20261231);
	TiaP = FCollisionQueryParams(SCENE_QUERY_STAT(DVKThu), false, this);
	for (TActorIterator<ADVKInvisibleWall> It(GetWorld()); It; ++It) { TiaP.AddIgnoredActor(*It); } // tường biển vô hình cũng là WorldStatic

	FHitResult H;
	int32 Dem[4] = { 0, 0, 0, 0 };
	DanChay.SetNum(Dan.Num());
	for (int32 D = 0; D < Dan.Num(); ++D)
	{
		const FDVKThuDan& N = Dan[D];
		FDan& G = DanChay[D];
		G.Tam = N.Tam;
		G.R = N.BanKinh;
		G.Keu = Rnd.FRandRange(3.f, 12.f);
		if (N.Loai == EDVKThu::Chuot)
		{
			if (N.Diem.Num() < 2) { ++So.DiemHong; continue; }
			G.Tich.Add(0.f);
			for (int32 I = 1; I < N.Diem.Num(); ++I) { G.Tich.Add(G.Tich.Last() + (float)FVector::Dist(N.Diem[I - 1].ViTri, N.Diem[I].ViTri)); }
		}
		else
		{
			FVector Giua = FVector::ZeroVector;
			for (const FDVKThuDiem& Q : N.Diem)
			{
				FVector P = Q.ViTri;
				if (N.Loai == EDVKThu::Doi)
				{
					// Có trần hoặc xà có va chạm ngay trên thì bám vào mặt dưới của nó; vì kèo không có va chạm thì giữ chỗ đã cho.
					if (Tia(P - FVector(0, 0, 5.f), P + FVector(0, 0, 60.f), H) && !H.bStartPenetrating) { P = H.ImpactPoint; }
				}
				// Nhà có thể đã đổi hình sau khi tính điểm: hạ xuống mặt thật, không thấy mặt đỡ thì bỏ.
				else if (!Tia(P + FVector(0, 0, 250.f), P - FVector(0, 0, 400.f), H) || H.bStartPenetrating || H.ImpactNormal.Z < 0.6f) { ++So.DiemHong; continue; }
				else { P = H.ImpactPoint; }
				G.Cho.Add(FTransform(FRotator(0.f, Q.Huong, 0.f), P));
				Giua += P;
			}
			G.Ban.Init(false, G.Cho.Num());
			if (N.Loai == EDVKThu::Doi && G.Cho.Num())
			{
				Giua /= G.Cho.Num();
				G.bThoang = !Tia(Giua + FVector(0, 0, 40.f), FVector(Giua.X, Giua.Y, N.Tam.Z), H);
				if (!G.bThoang) { G.Tam = Giua - FVector(0, 0, 70.f); G.R = 170.f; } // mái kín: chỉ lượn trong nhà
			}
		}
		// Chim có chỗ đậu thì mỗi con phải có chỗ riêng.
		const int32 SoCon = N.Loai == EDVKThu::Chuot || N.Diem.Num() == 0 ? N.SoCon : FMath::Min(N.SoCon, G.Cho.Num());
		for (int32 I = 0; I < SoCon; ++I)
		{
			FCon& C = Con.AddDefaulted_GetRef();
			C.D = D;
			C.Loai = N.Loai;
			C.I = Dem[(int32)N.Loai]++;
			C.Rieng = Rnd.FRandRange(0.f, 6.28f);
			C.Chieu = I % 3 == 2 ? -1.f : 1.f;
			C.R = G.R * Rnd.FRandRange(0.65f, 1.f);
			C.DZ = G.bThoang ? N.Cao * Rnd.FRandRange(-1.f, 1.f) : Rnd.FRandRange(-20.f, 20.f);
			C.Pha = C.Rieng;
			G.Con.Add(Con.Num() - 1);
		}
	}

	UStaticMesh* const Luoi[SoHinh] = { LuoiQuaDau, LuoiQuaBay, LuoiMongDau, LuoiMongBay, LuoiChuot, LuoiDoiTreo, LuoiDoiBay };
	const EDVKThu CuaLoai[SoHinh] = { EDVKThu::Qua, EDVKThu::Qua, EDVKThu::MongBien, EDVKThu::MongBien, EDVKThu::Chuot, EDVKThu::Doi, EDVKThu::Doi };
	const FTransform An(FQuat::Identity, FVector::ZeroVector, FVector::ZeroVector); // cỡ 0: engine đánh dấu instance là ẩn
	for (int32 K = 0; K < SoHinh; ++K)
	{
		const int32 N = Dem[(int32)CuaLoai[K]];
		VeBang.Add(nullptr);
		if (N == 0) { continue; }
		if (!Luoi[K]) { UE_LOG(LogDVK, Warning, TEXT("Dong vat: thieu luoi so %d"), K); }
		UInstancedStaticMeshComponent* C = NewObject<UInstancedStaticMeshComponent>(this, NAME_None, RF_Transient);
		C->SetMobility(EComponentMobility::Movable);
		C->SetStaticMesh(Luoi[K]);
		C->SetCollisionEnabled(ECollisionEnabled::NoCollision);
		C->SetGenerateOverlapEvents(false);
		C->SetCanEverAffectNavigation(false);
		C->SetReceivesDecals(false);
		C->SetCastShadow(K == QuaDau || K == QuaBay || K == HChuot || K == MongDau);
		C->bAffectDistanceFieldLighting = false;
		C->bAffectDynamicIndirectLighting = false;
		C->bVisibleInRayTracing = false;
		C->InstancingRandomSeed = 11 + K;
		C->SetNumCustomDataFloats(3);
		C->SetupAttachment(RootComponent);
		C->RegisterComponent();
		Hinh[K].Nay.Init(An, N);
		Hinh[K].Truoc.Init(An, N);
		Hinh[K].So.Init(0.f, N * 3);
		C->AddInstances(Hinh[K].Nay, false, true, false);
		C->SetHasPerInstancePrevTransforms(true);
		VeBang[K] = C;
	}

	ThuNapAm(AmQua, TEXT("SFX_Lang_Qua_Keu"), 6);
	ThuNapAm(AmVo, TEXT("SFX_Lang_Qua_VoCanh"), 3);
	ThuNapAm(AmMong, TEXT("SFX_Lang_MongBien"), 4);
	ThuNapAm(AmChit, TEXT("SFX_Lang_Chuot"), 4);
	GiamXa = ThuTaoGiam(this, 900.f, 9000.f);
	GiamGan = ThuTaoGiam(this, 250.f, 1800.f);
	So.SoCon = Con.Num();
	UE_LOG(LogDVK, Display, TEXT("Dong vat: %d dan, %d con (qua %d, mong bien %d, chuot %d, doi %d), bo %d cho dau, tieng %d tep"), Dan.Num(), Con.Num(), Dem[0], Dem[1], Dem[2], Dem[3], So.DiemHong, AmQua.Num() + AmVo.Num() + AmMong.Num() + AmChit.Num());
}

void ADVKFauna::EndPlay(const EEndPlayReason::Type Reason)
{
	if (Con.Num()) { UE_LOG(LogDVK, Display, TEXT("%s"), *BaoSoLieu()); }
	Super::EndPlay(Reason);
}

FDVKThuSoLieu ADVKFauna::LaySoLieu() const
{
	FDVKThuSoLieu R = So;
	R.MsTrungBinh = SoKhung > 0 ? (float)(TongMs / SoKhung) : 0.f;
	for (const FCon& C : Con) { R.DangHien += C.Viec != EViec::Tat && C.Viec != EViec::Tron ? 1 : 0; }
	return R;
}

FString ADVKFauna::BaoSoLieu() const
{
	const FDVKThuSoLieu R = LaySoLieu();
	return FString::Printf(TEXT("DONG VAT: con=%d hien=%d giat_bay=%d ve_dau=%d chuot_tron=%d xuyen_tuong=%d ho_san=%d cham_bay=%d diem_hong=%d nhay_lon_nhat=%.1fcm tick_tb=%.3fms tick_max=%.3fms"),
		R.SoCon, R.DangHien, R.GiatBay, R.VeDau, R.ChuotTron, R.XuyenTuong, R.HoSan, R.ChamBay, R.DiemHong, R.NhayLonNhat, R.MsTrungBinh, R.MsLonNhat);
}

void ADVKFauna::Ve(const FCon& C, int32 K, bool bHien, float Chuot)
{
	FHinh& X = Hinh[K];
	if (!X.Nay.IsValidIndex(C.I)) { return; }
	const bool bTruocAn = X.Nay[C.I].GetScale3D().IsZero();
	if (!bHien && bTruocAn) { return; }
	// Cỡ từng con chênh nhau vài phần trăm cho đỡ giống hệt.
	X.Nay[C.I] = FTransform(C.Q, C.P, bHien ? FVector(1.f + 0.07f * FMath::Sin(C.Rieng * 7.f)) : FVector::ZeroVector);
	if (bTruocAn) { X.Truoc[C.I] = X.Nay[C.I]; } // vừa hiện: không có vận tốc giả từ cỡ 0
	X.So[C.I * 3] = C.Pha;
	X.So[C.I * 3 + 1] = C.Bien;
	X.So[C.I * 3 + 2] = Chuot;
	X.bDoi = true;
}

void ADVKFauna::DayLen()
{
	for (int32 K = 0; K < SoHinh; ++K)
	{
		FHinh& X = Hinh[K];
		UInstancedStaticMeshComponent* C = VeBang[K];
		if (!C || !(X.bDoi || X.bDoiTruoc)) { continue; } // khung ngay sau khi dừng vẫn gửi một lần để vận tốc về 0
		C->BatchUpdateInstancesTransforms(0, X.Nay, X.Truoc, true, false, true);
		C->SetCustomData(0, X.Nay.Num() - 1, MakeArrayView(X.So), false);
		X.Truoc = X.Nay;
		X.bDoiTruoc = X.bDoi;
		X.bDoi = false;
	}
}

void ADVKFauna::Tieng(const TArray<TObjectPtr<USoundBase>>& Bo, const FVector& P, float Volume, bool bXa)
{
	if (Bo.Num() == 0) { return; }
	UGameplayStatics::PlaySoundAtLocation(this, Bo[Rnd.RandHelper(Bo.Num())], P, FRotator::ZeroRotator, Volume * Rnd.FRandRange(0.8f, 1.f), Rnd.FRandRange(0.94f, 1.06f), 0.f, bXa ? GiamXa : GiamGan);
}

int32 ADVKFauna::ChonCho(const FDan& G, int32 Cu)
{
	int32 Chon = INDEX_NONE, Dem = 0;
	for (int32 I = 0; I < G.Cho.Num(); ++I)
	{
		// Còn trống, người không đứng gần, và ưu tiên chỗ khác chỗ cũ.
		if (G.Ban[I] || I == Cu || Doa(G.Cho[I].GetLocation(), 1400.f)) { continue; }
		if (Rnd.RandHelper(++Dem) == 0) { Chon = I; }
	}
	return Chon == INDEX_NONE && G.Cho.IsValidIndex(Cu) && !G.Ban[Cu] && !Doa(G.Cho[Cu].GetLocation(), 1400.f) ? Cu : Chon;
}

void ADVKFauna::VeCho(FCon& C, int32 I)
{
	FDan& G = DanChay[C.D];
	C.Diem = I;
	G.Ban[I] = true;
	C.Viec = EViec::Dau;
	C.P = G.Cho[I].GetLocation();
	C.V = FVector::ZeroVector;
	C.Bien = 0.f;
	Ve(C, HinhBay(C.Loai), false);
	Ve(C, HinhDau(C.Loai), true);
}

void ADVKFauna::BatDan(int32 D, bool bBat)
{
	FDan& G = DanChay[D];
	G.bGan = bBat;
	for (bool& X : G.Ban) { X = false; }
	for (int32 N : G.Con)
	{
		FCon& C = Con[N];
		C.T = 0.f;
		if (!bBat)
		{
			C.Viec = EViec::Tat;
			Ve(C, HinhBay(C.Loai), false);
			Ve(C, HinhDau(C.Loai), false);
		}
		else if (C.Loai == EDVKThu::Chuot)
		{
			C.S = Rnd.FRandRange(0.15f, 0.85f) * G.Tich.Last();
			C.Dich = C.S;
			C.P = TrenDuong(G, Dan[D].Diem, C.S);
			C.Q = FQuat(FVector::UpVector, C.Rieng);
			C.Cho = Rnd.FRandRange(0.f, 3.f);
			C.Lat = 0;
			// Ra khỏi hang đúng cách nếu người đang ở ngay đó.
			C.Viec = Doa(C.P, GanChuot + 300.f) || !HaSan(C) ? EViec::Tron : EViec::An;
			if (C.Viec == EViec::Tron) { C.S = 0.f; C.Cho = 8.f; }
		}
		else if (G.Cho.Num())
		{
			int32 I = Rnd.RandHelper(G.Cho.Num());
			while (G.Ban[I]) { I = (I + 1) % G.Cho.Num(); } // số con không vượt số chỗ
			C.Q = G.Cho[I].GetRotation();
			VeCho(C, I);
		}
		else
		{
			C.Viec = EViec::Bay;
			C.T = 10.f;
			C.HanBay = MAX_flt;
			C.Goc = Rnd.FRandRange(0.f, 6.28f);
			C.P = G.Tam + FVector(FMath::Cos(C.Goc) * C.R, FMath::Sin(C.Goc) * C.R, C.DZ);
			C.V = FVector(-FMath::Sin(C.Goc), FMath::Cos(C.Goc), 0.f) * C.Chieu * ThuLoai(C.Loai).Toc;
			C.Q = C.V.ToOrientationQuat();
			C.Bien = 0.5f;
		}
	}
}

void ADVKFauna::CatCanh(FCon& C)
{
	FDan& G = DanChay[C.D];
	const FThuLoai& L = ThuLoai(C.Loai);
	if (G.Ban.IsValidIndex(C.Diem)) { G.Ban[C.Diem] = false; }
	FVector Xa = bCoNguoi ? (C.P - Nguoi).GetSafeNormal2D() : FVector::ForwardVector;
	if (Xa.IsZero()) { Xa = FVector::ForwardVector; }
	Xa = Xa.RotateAngleAxis(Rnd.FRandRange(-45.f, 45.f), FVector::UpVector);
	C.P += FVector(0, 0, L.Nang);
	C.V = C.Loai == EDVKThu::Doi ? Xa * 90.f + FVector(0, 0, -60.f) : Xa * 160.f + FVector(0, 0, 240.f);
	C.Viec = EViec::Bay;
	C.T = 0.f;
	C.HanBay = (C.Loai == EDVKThu::Doi ? 20.f : 13.f) + Rnd.FRandRange(0.f, 14.f);
	C.Goc = FMath::Atan2(C.P.Y - G.Tam.Y, C.P.X - G.Tam.X);
	C.Bien = 1.f;
	C.Tranh = FVector::ZeroVector;
	++So.GiatBay;
	Ve(C, HinhDau(C.Loai), false);
	Ve(C, HinhBay(C.Loai), true);
	if (C.Loai == EDVKThu::Qua || C.Loai == EDVKThu::MongBien)
	{
		if (Rnd.GetFraction() < 0.6f) { Tieng(AmVo, C.P, 1.f, false); }
		if (Rnd.GetFraction() < 0.45f) { Tieng(C.Loai == EDVKThu::Qua ? AmQua : AmMong, C.P, 1.f, true); }
	}
}

void ADVKFauna::TickDau(FCon& C, float Dt)
{
	FDan& G = DanChay[C.D];
	if (C.Viec == EViec::SapBay)
	{
		C.Cho -= Dt;
		if (C.Cho <= 0.f) { CatCanh(C); }
		return;
	}
	if (!Doa(C.P, C.Loai == EDVKThu::Doi ? GanDoi : GanChim)) { return; }
	// Một con giật mình thì cả nhóm quanh đó bay theo, lệch nhau một chút.
	for (int32 N : G.Con)
	{
		FCon& X = Con[N];
		const float Cach = (float)FVector::Dist(X.P, C.P);
		if (X.Viec == EViec::Dau && Cach < 1500.f) { X.Viec = EViec::SapBay; X.Cho = &X == &C ? 0.f : Rnd.FRandRange(0.05f, 0.4f) + Cach * 0.0004f; }
	}
}

void ADVKFauna::TickBay(FCon& C, float Dt)
{
	FDan& G = DanChay[C.D];
	const FThuLoai& L = ThuLoai(C.Loai);
	C.T += Dt;
	const FVector Cu = C.P, VCu = C.V;
	const bool bDoi = C.Loai == EDVKThu::Doi;
	float Ngua = 0.f; // ngửa thân khi hãm để đậu
	if (C.Viec == EViec::Ve)
	{
		const FVector Dich = G.Cho[C.Diem].GetLocation() + FVector(0, 0, L.Nang);
		const float Xa = (float)FVector::Dist(Dich, C.P);
		if (Doa(Dich, 1000.f) || C.T > 25.f) { G.Ban[C.Diem] = false; C.Viec = EViec::Bay; C.T = 3.f; C.HanBay = 12.f; } // có người tới chỗ định đậu: bay tiếp
		else if (Xa < 230.f) { C.Viec = EViec::Dap; C.T = Dt; C.A = C.P; C.VA = C.V; C.HanBay = FMath::Clamp(Xa / 160.f, 0.6f, 1.5f); }
	}
	if (C.Viec == EViec::Dap)
	{
		// Đoạn cuối theo đường cong Hermite: đến đúng chỗ, đúng lúc, không giật.
		const FVector Dich = G.Cho[C.Diem].GetLocation() + FVector(0, 0, L.Nang), VB(0, 0, bDoi ? 50.f : -50.f);
		const float U = FMath::Min(C.T / C.HanBay, 1.f), U2 = U * U, U3 = U2 * U;
		C.P = C.A * (2.f * U3 - 3.f * U2 + 1.f) + C.VA * (C.HanBay * (U3 - 2.f * U2 + U)) + Dich * (3.f * U2 - 2.f * U3) + VB * (C.HanBay * (U3 - U2));
		C.V = (C.P - Cu) / FMath::Max(Dt, 1e-4f);
		Ngua = 32.f * ThuMuot(U * 1.6f) * (1.f - ThuMuot((U - 0.8f) * 5.f));
		if (U >= 1.f)
		{
			C.Q = FQuat(FVector::UpVector, C.Q.Rotator().Yaw * UE_PI / 180.0); // đứng thẳng, giữ hướng vừa bay tới
			++So.VeDau;
			VeCho(C, C.Diem);
			return;
		}
	}
	else
	{
		FVector Muon;
		if (C.Viec == EViec::Ve)
		{
			const FVector Dich = G.Cho[C.Diem].GetLocation() + FVector(0, 0, L.Nang);
			const float Ngang = (float)FVector::Dist2D(Dich, C.P);
			const FVector Toi = Dich + FVector(0, 0, FMath::Clamp(Ngang * (bDoi ? 2.5f : 0.5f), 0.f, bDoi ? 900.f : 1000.f)) - C.P; // xuống theo phễu, tránh đâm ngang vào tường
			const float Xa = (float)FVector::Dist(Dich, C.P);
			Muon = Toi.GetSafeNormal() * FMath::Clamp(Xa * 1.5f, 170.f, L.Toc);
		}
		else
		{
			const float ToiDa = G.bThoang ? L.Toc : 260.f;
			C.Goc += C.Chieu * ToiDa / FMath::Max(C.R, 100.f) * Dt;
			const FVector Vong(FMath::Cos(C.Goc), FMath::Sin(C.Goc), 0.f), Tiep(-Vong.Y * C.Chieu, Vong.X * C.Chieu, 0.f);
			const FVector Dich = G.Tam + Vong * C.R + FVector(0, 0, C.DZ + 60.f * FMath::Sin(C.T * 0.35f + C.Rieng));
			Muon = Tiep * ToiDa + (Dich - C.P) * 0.9f;
			if (bDoi)
			{
				if (G.bThoang && C.P.Z < G.Tam.Z - 250.f) { Muon = FVector(FMath::Cos(C.T * 4.f + C.Rieng) * 160.f, FMath::Sin(C.T * 4.f + C.Rieng) * 160.f, 460.f); } // xoáy lên khỏi mái đã sập
				Muon += FVector(FMath::Sin(C.T * 5.1f + C.Rieng), FMath::Cos(C.T * 4.3f + 2.f * C.Rieng), 0.6f * FMath::Sin(C.T * 6.7f + C.Rieng)) * (G.bThoang ? 260.f : 90.f);
			}
			else { Muon = FMath::Lerp(C.V.GetSafeNormal() * L.Toc * 0.75f + FVector(0, 0, 160.f), Muon, ThuMuot((C.T - 0.5f) / 2.f)); } // vài giây đầu bay thẳng ra và lên
			Muon = Muon.GetClampedToMaxSize(ToiDa * 1.15f);
			if (C.T > C.HanBay && G.Cho.Num())
			{
				const int32 I = ChonCho(G, C.Diem);
				if (I == INDEX_NONE) { C.HanBay = C.T + 4.f; }
				else { C.Diem = I; G.Ban[I] = true; C.Viec = EViec::Ve; C.T = 0.f; }
			}
		}
		FHitResult H;
		// Nhìn trước nửa giây, mỗi con ba khung một lần.
		if ((SoKhung + C.I) % 3 == 0 && Tia(C.P, C.P + C.V * 0.5f, H)) { C.Tranh = (FVector(H.ImpactNormal) + FVector(0, 0, 0.5f)) * L.Toc * 1.3f; }
		C.Tranh *= FMath::Exp(-2.5f * Dt);
		C.V += (Muon + C.Tranh - C.V).GetClampedToMaxSize(L.Gia * Dt);
		C.P += C.V * Dt;
		if (Tia(Cu, C.P, H))
		{
			// Không bao giờ đi xuyên: dừng trước mặt chắn và bật ra.
			++So.ChamBay;
			C.P = H.bStartPenetrating ? Cu + FVector(0, 0, 8.f) : FVector(H.ImpactPoint) + FVector(H.ImpactNormal) * 8.f;
			C.V = C.V.MirrorByVector(H.ImpactNormal) * 0.6f + FVector(0, 0, 80.f);
		}
	}
	So.NhayLonNhat = FMath::Max(So.NhayLonNhat, (float)FMath::Max(0.0, FVector::Dist(Cu, C.P) - FMath::Max(VCu.Size(), C.V.Size()) * Dt));

	const float Nhanh = (float)C.V.Size(), Doc = Nhanh > 1.f ? (float)C.V.Z / Nhanh : 0.f;
	const float Re = Dt > 1e-4f && Nhanh > 50.f ? (float)FVector::CrossProduct(VCu.GetSafeNormal2D(), C.V.GetSafeNormal2D()).Z / Dt : 0.f; // rad/s, dương là rẽ phải
	const float Huong = C.V.SizeSquared2D() > 400.f ? (float)C.V.ToOrientationRotator().Yaw : (float)C.Q.Rotator().Yaw;
	const FRotator Muon(FMath::Clamp(FMath::RadiansToDegrees(FMath::Asin(FMath::Clamp(Doc, -1.f, 1.f))) * 0.7f * FMath::Min(Nhanh / 350.f, 1.f), -35.f, 40.f) + Ngua, Huong, FMath::Clamp(Re * 32.f, -45.f, 45.f));
	C.Q = FQuat::Slerp(C.Q, Muon.Quaternion(), 1.f - FMath::Exp(-7.f * Dt)).GetNormalized();

	// Đập cánh khi leo, hãm hoặc bay chậm; đường dài thì xen kẽ lượn.
	const float Song = FMath::Sin(C.T * (C.Loai == EDVKThu::Qua ? 0.8f : 0.5f) + C.Rieng);
	const bool bGang = bDoi || C.Viec != EViec::Bay || C.T < 2.5f || Doc > 0.12f || Nhanh < L.Toc * 0.6f;
	const float Can = bGang ? 1.f : C.Loai == EDVKThu::Qua ? (Song > 0.55f ? 0.1f : 0.8f) : (Song > 0.45f ? 0.7f : 0.05f);
	C.Bien = FMath::FInterpTo(C.Bien, Can, Dt, 4.f);
	C.Pha = FMath::Fmod(C.Pha + UE_TWO_PI * L.NhipCanh * (C.T < 1.5f || C.Viec == EViec::Dap ? 1.3f : 1.f) * Dt, UE_TWO_PI);
	Ve(C, HinhBay(C.Loai), true);
}

FVector ADVKFauna::TrenDuong(const FDan& G, const TArray<FDVKThuDiem>& Diem, float S) const
{
	int32 I = 1;
	while (I < G.Tich.Num() - 1 && S > G.Tich[I]) { ++I; }
	const float Dai = FMath::Max(G.Tich[I] - G.Tich[I - 1], 1.f);
	return FMath::Lerp(Diem[I - 1].ViTri, Diem[I].ViTri, (double)FMath::Clamp((S - G.Tich[I - 1]) / Dai, 0.f, 1.f));
}

bool ADVKFauna::HaSan(FCon& C) const
{
	FHitResult H;
	if (!Tia(C.P + FVector(0, 0, 28.f), C.P - FVector(0, 0, 40.f), H) || H.bStartPenetrating) { return false; }
	if (H.ImpactPoint.Z - C.P.Z > 8.f) { return false; } // chỗ này đang có đồ vật: không chui ra trên nóc nó
	C.P.Z = H.ImpactPoint.Z;
	return true;
}

bool ADVKFauna::DiChuot(FCon& C, float Toc, float Dt)
{
	const FDan& G = DanChay[C.D];
	const float Buoc = FMath::Min(Toc * Dt, FMath::Abs(C.Dich - C.S)), S = C.S + FMath::Sign(C.Dich - C.S) * Buoc;
	FVector N = TrenDuong(G, Dan[C.D].Diem, S);
	N.Z = C.P.Z;
	const FVector Huong = (N - C.P).GetSafeNormal2D(), Cao(0, 0, 6.f);
	if (Huong.IsZero()) { C.S = S; return true; }
	FHitResult H;
	if (Tia(C.P + Cao, N + Huong * 11.f + Cao, H)) { return false; }                                       // tường hoặc đồ vật ngay trước mũi
	if (Tia(C.P + FVector(0, 0, 14.f), N + Huong * 11.f + FVector(0, 0, 14.f), H)) { return false; }                // vật nhô ra ngang lưng, tia thấp không thấy
	if (!Tia(N + FVector(0, 0, 28.f), N - FVector(0, 0, 40.f), H) || H.bStartPenetrating || H.ImpactNormal.Z < 0.6f) { return false; } // hết sàn hoặc bậc quá cao
	if (H.ImpactPoint.Z - C.P.Z > 8.f) { return false; } // không nhảy bậc cao hơn thân trong một khung
	const FVector Cu = C.P;
	C.P = FVector(N.X, N.Y, H.ImpactPoint.Z);
	C.S = S;
	// Đo lại độc lập với phép chặn ở trên: tia khác độ cao, từ chỗ cũ tới chỗ mới.
	if (Tia(Cu + FVector(0, 0, 9.f), C.P + FVector(0, 0, 9.f), H))
	{
		++So.XuyenTuong;
		UE_LOG(LogDVK, Warning, TEXT("DONG VAT xuyen: %s -> %s, luoi %s"), *Cu.ToCompactString(), *C.P.ToCompactString(), *GetNameSafe(H.GetActor()));
	}
	if (!Tia(C.P + FVector(0, 0, 9.f), C.P - FVector(0, 0, 5.f), H)) { ++So.HoSan; }
	C.Q = FQuat::Slerp(C.Q, FRotator(0.f, Huong.ToOrientationRotator().Yaw, 0.f).Quaternion(), 1.f - FMath::Exp(-14.f * Dt)).GetNormalized();
	return true;
}

void ADVKFauna::TickChuot(FCon& C, float Dt)
{
	const FDan& G = DanChay[C.D];
	const float Dai = G.Tich.Last();
	if (C.Viec == EViec::Tron)
	{
		C.Cho -= Dt;
		if (C.Cho > 0.f) { return; }
		C.P = TrenDuong(G, Dan[C.D].Diem, C.S);
		if (Doa(C.P, GanChuot + 350.f) || !HaSan(C)) { C.Cho = 2.f; return; }
		C.Viec = EViec::An;
		C.Dich = Rnd.FRandRange(0.15f, 0.85f) * Dai;
		C.Lat = 0;
	}
	if (C.Viec == EViec::An && Doa(C.P, GanChuot))
	{
		// Chạy về hang nào xa người hơn; đã sát một hang thì chui luôn.
		const FVector Doc = TrenDuong(G, Dan[C.D].Diem, FMath::Min(C.S + 20.f, Dai)) - TrenDuong(G, Dan[C.D].Diem, FMath::Max(C.S - 20.f, 0.f));
		C.Dich = C.S < 80.f ? 0.f : C.S > Dai - 80.f ? Dai : FVector::DotProduct(Doc, C.P - Nguoi) >= 0.0 ? Dai : 0.f;
		C.Viec = EViec::Chay;
		C.Lat = 0;
		C.Cho = 0.f;
		if (Rnd.GetFraction() < 0.6f) { Tieng(AmChit, C.P, 1.f, false); }
	}
	float Can = 0.f;
	if (C.Viec == EViec::Chay)
	{
		Can = 1.f;
		if (C.Cho > 0.f) { C.Cho -= Dt; Can = 0.f; }
		else if (!DiChuot(C, ThuChuotChay, Dt))
		{
			C.Dich = C.Dich > 0.f ? 0.f : Dai; // bị chặn: quay đầu, hai phía đều kẹt thì nép lại một lúc
			if (++C.Lat % 2 == 0) { C.Cho = 0.6f; }
		}
		if (C.S < 2.f || C.S > Dai - 2.f)
		{
			C.Viec = EViec::Tron;
			C.Cho = Rnd.FRandRange(10.f, 22.f);
			++So.ChuotTron;
			Ve(C, HChuot, false);
			return;
		}
		if (C.Lat > 1 && !Doa(C.P, GanChuot + 200.f)) { C.Viec = EViec::An; C.Dich = C.S; }
	}
	else if (FMath::Abs(C.Dich - C.S) > 1.f)
	{
		Can = 0.45f;
		if (!DiChuot(C, ThuChuotBo, Dt)) { C.Dich = C.S; C.Cho = Rnd.FRandRange(0.5f, 2.f); }
	}
	else
	{
		C.Cho -= Dt;
		if (C.Cho <= 0.f) { C.Cho = Rnd.FRandRange(1.f, 4.5f); C.Dich = FMath::Clamp(C.S + (float)Rnd.FRandRange(-180.f, 180.f), 40.f, FMath::Max(Dai - 40.f, 40.f)); }
	}
	C.Bien = FMath::FInterpTo(C.Bien, Can, Dt, 12.f);
	C.Pha = FMath::Fmod(C.Pha + UE_TWO_PI * ThuLoai(C.Loai).NhipCanh * (C.Viec == EViec::Chay ? 1.f : 0.45f) * Dt, UE_TWO_PI);
	Ve(C, HChuot, true, 1.f);
}

void ADVKFauna::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	const APlayerController* PC = GetWorld()->GetFirstPlayerController();
	if (!PC || Con.Num() == 0) { return; }
	const uint64 T0 = FPlatformTime::Cycles64();
	const float Dt = FMath::Min(DeltaSeconds, 0.1f);
	// Khoảng cách tắt tính theo máy quay (kể cả máy quay đặt tay lúc chụp ảnh); phản ứng tính theo nhân vật.
	FRotator Boqua;
	PC->GetPlayerViewPoint(Mat, Boqua);
	const APawn* Pawn = PC->GetPawn();
	bCoNguoi = Pawn != nullptr;
	if (Pawn) { Nguoi = Pawn->GetActorLocation(); }
	bChem = false;
	if (const ADVKKnight* K = Cast<ADVKKnight>(Pawn))
	{
		bChem = DemChem >= 0 && K->SlashPeaks > DemChem;
		DemChem = K->SlashPeaks;
		ChoChem = Nguoi;
	}

	for (int32 D = 0; D < DanChay.Num(); ++D)
	{
		FDan& G = DanChay[D];
		if (G.Con.Num() == 0) { continue; }
		const EDVKThu Loai = Dan[D].Loai;
		// Bật vào gần hơn tắt 5%, để đứng ngay ranh giới không nhấp nháy.
		const float Xa = (float)FVector::Dist2D(Mat, G.Tam) - (Loai == EDVKThu::Chuot ? G.Tich.Last() * 0.5f : G.R), Han = ThuLoai(Loai).TamXa;
		if (G.bGan ? Xa > Han : Xa < Han * 0.95f) { BatDan(D, !G.bGan); }
		if (!G.bGan) { continue; }
		for (int32 N : G.Con)
		{
			FCon& C = Con[N];
			switch (C.Viec)
			{
			case EViec::Dau: case EViec::SapBay: TickDau(C, Dt); break;
			case EViec::Bay: case EViec::Ve: case EViec::Dap: TickBay(C, Dt); break;
			case EViec::An: case EViec::Chay: case EViec::Tron: TickChuot(C, Dt); break;
			default: break;
			}
		}
		if (Loai == EDVKThu::Qua || Loai == EDVKThu::MongBien)
		{
			G.Keu -= Dt;
			if (G.Keu <= 0.f)
			{
				G.Keu = Rnd.FRandRange(7.f, 20.f);
				const FCon& C = Con[G.Con[Rnd.RandHelper(G.Con.Num())]];
				if (FVector::DistSquared(C.P, Mat) < FMath::Square(9900.0)) { Tieng(Loai == EDVKThu::Qua ? AmQua : AmMong, C.P, 0.8f, true); }
			}
		}
	}
	DayLen();
	const double Ms = FPlatformTime::ToMilliseconds64(FPlatformTime::Cycles64() - T0);
	TongMs += Ms;
	++SoKhung;
	if (SoKhung > 5) { So.MsLonNhat = FMath::Max(So.MsLonNhat, (float)Ms); }
}
