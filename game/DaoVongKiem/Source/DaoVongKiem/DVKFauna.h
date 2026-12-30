#pragma once
#include "CoreMinimal.h"
#include "CollisionQueryParams.h"
#include "Math/RandomStream.h"
#include "GameFramework/Actor.h"
#include "DVKFauna.generated.h"

class ADVKKnight;
class UInstancedStaticMeshComponent;
class USoundAttenuation;
class USoundBase;
class UStaticMesh;

UENUM(BlueprintType)
enum class EDVKThu : uint8 { Qua, MongBien, Chuot, Doi };

/** Chỗ đậu, chỗ treo, hoặc mốc trên đường chuột chạy. */
USTRUCT(BlueprintType)
struct FDVKThuDiem
{
	GENERATED_BODY()
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FVector ViTri = FVector::ZeroVector;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float Huong = 0.f;
};

/** Một đàn. Chuột: Diem là đường chạy men tường, hai đầu là hang. Loài bay: Diem là chỗ đậu, để trống thì bay suốt quanh Tam. */
USTRUCT(BlueprintType)
struct FDVKThuDan
{
	GENERATED_BODY()
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FName Ten;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") EDVKThu Loai = EDVKThu::Qua;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") FVector Tam = FVector::ZeroVector;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float BanKinh = 1400.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float Cao = 300.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") int32 SoCon = 3;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<FDVKThuDiem> Diem;
};

/** Số liệu cho bài thử. */
USTRUCT(BlueprintType)
struct FDVKThuSoLieu
{
	GENERATED_BODY()
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 SoCon = 0;
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 DangHien = 0;
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 GiatBay = 0;     // lần một con chim hay dơi bị giật mình bay lên
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 VeDau = 0;       // lần về đậu lại
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 ChuotTron = 0;
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 XuyenTuong = 0;  // chuột đi qua WorldStatic, đo lại sau khi đã dời; phải bằng 0
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 HoSan = 0;       // chuột cách sàn quá 5 cm; phải bằng 0
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 ChamBay = 0;     // đang bay thì gặp vật cản và bật ra, không đi xuyên
	UPROPERTY(BlueprintReadOnly, Category = "DVK") int32 DiemHong = 0;    // chỗ đậu không tìm thấy mặt đỡ, đã bỏ
	UPROPERTY(BlueprintReadOnly, Category = "DVK") float NhayLonNhat = 0.f; // cm một con dời trong một khung ngoài phần do vận tốc: đo độ giật
	UPROPERTY(BlueprintReadOnly, Category = "DVK") float MsTrungBinh = 0.f;
	UPROPERTY(BlueprintReadOnly, Category = "DVK") float MsLonNhat = 0.f;
};

/**
 * Cả đàn thú của làng: quạ, mòng biển, chuột, dơi. Một actor, bảy lưới instance, một Tick. Đặt ở gốc tọa độ; dữ liệu do script dựng map điền.
 * Cánh, chân, đuôi động trong vật liệu M_Fauna theo ba số riêng của từng con; con đang đậu không tốn gì trên CPU.
 * -DVKKhongThu: không sinh con nào.
 */
UCLASS()
class ADVKFauna : public AActor
{
	GENERATED_BODY()
public:
	ADVKFauna();
	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;
	virtual void Tick(float DeltaSeconds) override;

	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TArray<FDVKThuDan> Dan;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> LuoiQuaDau;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> LuoiQuaBay;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> LuoiMongDau;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> LuoiMongBay;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> LuoiChuot;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> LuoiDoiTreo;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> LuoiDoiBay;
	/** Người tới gần mức này thì bay, chạy. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float GanChim = 800.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float GanDoi = 700.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float GanChuot = 400.f;
	/** Chém trong khoảng này cũng làm chúng giật mình. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float GanChem = 1500.f;

	UFUNCTION(BlueprintCallable, Category = "DVK") FDVKThuSoLieu LaySoLieu() const;
	/** Một dòng để ghi vào log bài thử. */
	UFUNCTION(BlueprintCallable, Category = "DVK") FString BaoSoLieu() const;

private:
	enum class EViec : uint8 { Tat, Dau, SapBay, Bay, Ve, Dap, An, Chay, Tron };
	enum EHinh : int32 { QuaDau, QuaBay, MongDau, MongBay, HChuot, DoiTreo, DoiBay, SoHinh };
	struct FCon
	{
		int32 D = 0;             // đàn
		int32 I = 0;             // thứ tự trong loài, cũng là số instance
		EDVKThu Loai = EDVKThu::Qua;
		EViec Viec = EViec::Tat;
		FVector P = FVector::ZeroVector, V = FVector::ZeroVector, A = FVector::ZeroVector, VA = FVector::ZeroVector, Tranh = FVector::ZeroVector;
		FQuat Q = FQuat::Identity;
		float Pha = 0.f, Bien = 0.f, T = 0.f, Cho = 0.f, HanBay = 0.f, Rieng = 0.f;
		float Goc = 0.f, R = 0.f, DZ = 0.f, Chieu = 1.f;  // vòng lượn
		float S = 0.f, Dich = 0.f;                          // chuột: vị trí và đích trên đường
		int32 Diem = INDEX_NONE;
		int32 Lat = 0;                                      // chuột bị chặn mấy lần liền
	};
	struct FDan
	{
		TArray<FTransform> Cho;     // chỗ đậu đã hạ xuống mặt thật
		TArray<bool> Ban;           // chỗ đã có con đậu hoặc đang về
		TArray<int32> Con;
		TArray<float> Tich;         // chuột: độ dài cộng dồn
		FVector Tam = FVector::ZeroVector;
		float R = 0.f, Keu = 5.f;
		bool bGan = false, bThoang = true;
	};
	struct FHinh
	{
		TArray<FTransform> Nay, Truoc;
		TArray<float> So;
		bool bDoi = false, bDoiTruoc = false;
	};

	void BatDan(int32 D, bool bBat);
	void TickBay(FCon& C, float Dt);
	void TickDau(FCon& C, float Dt);
	void TickChuot(FCon& C, float Dt);
	void CatCanh(FCon& C);
	void VeCho(FCon& C, int32 Diem);
	int32 ChonCho(const FDan& G, int32 Cu);
	bool HaSan(FCon& C) const;
	bool DiChuot(FCon& C, float Toc, float Dt);
	FVector TrenDuong(const FDan& G, const TArray<FDVKThuDiem>& Diem, float S) const;
	void Ve(const FCon& C, int32 Hinh, bool bHien, float Chuot = 0.f);
	void DayLen();
	bool Tia(const FVector& A, const FVector& B, FHitResult& H) const;
	bool Doa(const FVector& P, float Gan) const;
	void Tieng(const TArray<TObjectPtr<USoundBase>>& Bo, const FVector& P, float Volume, bool bXa);
	static int32 HinhDau(EDVKThu L);
	static int32 HinhBay(EDVKThu L);

	UPROPERTY(Transient) TArray<TObjectPtr<UInstancedStaticMeshComponent>> VeBang;
	UPROPERTY(Transient) TArray<TObjectPtr<USoundBase>> AmQua;
	UPROPERTY(Transient) TArray<TObjectPtr<USoundBase>> AmVo;
	UPROPERTY(Transient) TArray<TObjectPtr<USoundBase>> AmMong;
	UPROPERTY(Transient) TArray<TObjectPtr<USoundBase>> AmChit;
	UPROPERTY(Transient) TObjectPtr<USoundAttenuation> GiamXa;
	UPROPERTY(Transient) TObjectPtr<USoundAttenuation> GiamGan;
	TArray<FCon> Con;
	TArray<FDan> DanChay;
	FHinh Hinh[SoHinh];
	FCollisionQueryParams TiaP;
	FRandomStream Rnd;
	FDVKThuSoLieu So;
	FVector Nguoi = FVector::ZeroVector, Mat = FVector::ZeroVector, ChoChem = FVector::ZeroVector;
	bool bCoNguoi = false, bChem = false;
	int32 DemChem = -1;
	double TongMs = 0.0;
	int64 SoKhung = 0;
};
