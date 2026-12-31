#pragma once
#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "DVKWeather.generated.h"

class UAudioComponent;
class UDirectionalLightComponent;
class UExponentialHeightFogComponent;
class UMaterialInstanceDynamic;
class UPrimitiveComponent;
class USceneCaptureComponent2D;
class USkyLightComponent;
class USoundBase;
class UTextureRenderTarget2D;

/** Một kiểu thời tiết. Tên và số lấy từ vfx/weather/mockup/thoi_tiet.js (KIEU), mọi số từ 0 đến 1. */
struct FDVKWeatherKind
{
	enum { Rain, Wind, Wet, Puddle, Fog, Cloud, Dark, Storm, Num };
	const TCHAR* Key;
	const TCHAR* Label;
	float V[Num];
};

/**
 * Thời tiết của màn chơi: đổi kiểu, chuyển dần các số, chỉnh đèn, sương, vòm trời, gió cỏ, tiếng, và giao số cho lượt vẽ FDVKWeatherView.
 * Lúc vào game là "Hiện tại": không đọc, không sửa gì của map. Mọi giá trị gốc được chụp lại ngay trước lần đổi đầu tiên và trả về đúng khi quay lại "Hiện tại".
 * Lệnh thử: dvk.ThoiTiet <goc|phun|dam|bao|suong|tanh> [1: đổi ngay], dvk.Set [1: giữ chớp, 0: thôi].
 */
UCLASS()
class UDVKWeather : public UTickableWorldSubsystem
{
	GENERATED_BODY()
public:
	void Next();
	void Set(int32 Index, bool bNow = false);
	const TCHAR* Label() const;
	void Strike();
	float HoldFlash = 0.f;
	static int32 Find(const FString& Key);

	virtual void OnWorldBeginPlay(UWorld& World) override;
	virtual void Deinitialize() override;
	virtual void Tick(float Dt) override;
	virtual TStatId GetStatId() const override;

protected:
	virtual bool DoesSupportWorldType(const EWorldType::Type Type) const override { return Type == EWorldType::Game || Type == EWorldType::PIE; }

private:
	void Grab();
	void Light();
	void Shelter();
	void Sound(float Dt);

	int32 Kind = 0;
	float V[FDVKWeatherKind::Num] = {};
	bool bGrabbed = false, bAwake = false;
	float Clock = 0.f, Gust = 0.f, GustRun = 0.f, Drift = 0.f;
	float NextStrike = 3.f, SinceStrike = 100.f, StrikePower = 0.f, Flash = 0.f, BoltYaw = 0.f, BoltSeed = 0.f, Thunder = -1.f;

	struct FBase
	{
		float Sun = 0.f, Sky = 0.f, FogDensity = 0.f, FogFall = 0.f;
		FLinearColor SkyColor, FogColor, FogSun, FogGlow;
		FLinearColor Dome[4];
	} Base;
	UPROPERTY(Transient) TObjectPtr<UDirectionalLightComponent> Sun;
	UPROPERTY(Transient) TObjectPtr<USkyLightComponent> Sky;
	UPROPERTY(Transient) TObjectPtr<UExponentialHeightFogComponent> Fog;
	UPROPERTY(Transient) TObjectPtr<UMaterialInstanceDynamic> Dome;
	UPROPERTY(Transient) TObjectPtr<UDirectionalLightComponent> FlashLight;
	// Đèn giả ánh trời lọt vào lâu đài (nhãn DVKSangTroi, d11_anh_sang_ue.py): tối đi khi mây mưa, lóe theo chớp.
	UPROPERTY(Transient) TArray<TObjectPtr<class ULocalLightComponent>> SkyHoles;
	TArray<float> SkyHoleBase;
	// Xác treo (nhãn DVKDungDua, b5_canh.py): đung đưa quanh đầu dây, tức gốc của actor. Xa hơn 90 m thì đứng yên.
	UPROPERTY(Transient) TArray<TObjectPtr<AActor>> Swinging;
	TArray<FQuat> SwingBase;
	void Swing();
	bool bMovers = false;
	void FindMovers();
	// Đèn chậu than (nhãn DVKLua, d11_anh_sang_ue.py): bập bùng. Xa hơn 45 m thì giữ nguyên.
	UPROPERTY(Transient) TArray<TObjectPtr<class ULocalLightComponent>> Braziers;
	TArray<float> BrazierBase;
	void Flicker();
	UPROPERTY(Transient) TArray<TObjectPtr<UMaterialInstanceDynamic>> Leaves;
	TArray<float> LeafSway;

	UPROPERTY(Transient) TObjectPtr<USceneCaptureComponent2D> Eye; // nhìn từ trên xuống, để biết chỗ nào có mái che
	UPROPERTY(Transient) TObjectPtr<UTextureRenderTarget2D> EyeMap;
	FVector EyeAt = FVector::ZeroVector;
	bool bSeen = false;

	UPROPERTY(Transient) TObjectPtr<UAudioComponent> RainBed;
	UPROPERTY(Transient) TObjectPtr<UAudioComponent> WindBed;
	UPROPERTY(Transient) TArray<TObjectPtr<USoundBase>> Thunders;
	float Cover = 0.f, CoverNow = 0.f, NextTrace = 0.f;

	TSharedPtr<class FDVKWeatherView, ESPMode::ThreadSafe> Draw;
};
