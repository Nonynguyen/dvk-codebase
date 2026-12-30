#pragma once
#include "CoreMinimal.h"
#include "Engine/EngineBaseTypes.h"

class ADVKKnight;
class FAudioDevice;

/**
 * Cờ -DVKRecord: ghi đầu ra tổng ra WAV và nhật ký âm ra CSV, để kiểm âm bằng máy. Không có cờ thì không tạo.
 * Ra thư mục -DVKOut= (hoặc Saved/DVKAm): am_tong.wav (float 32 bit, thấy được đỉnh vượt 0 dBFS), am_su_kien.csv, am_khung.csv.
 * Ghi tệp lúc hủy, tức EndPlay của nhân vật: khi đó thiết bị âm còn sống.
 */
class FDVKAudioLog
{
public:
	struct FCounts { const float* Beds; const int32* Whooshes; const int32* Footsteps; };
	static TUniquePtr<FDVKAudioLog> Make(ADVKKnight* InKnight, const FCounts& InCounts);
	~FDVKAudioLog();
	void Event(const TCHAR* Kind, const FString& Sound, FName Clip, const FVector& At, float Volume, float Pitch, const FString& Ground, int32 Zone);

private:
	FDVKAudioLog(ADVKKnight* InKnight, const FCounts& InCounts, const FString& InDir);
	void Frame(UWorld* World, ELevelTick Type, float Dt);
	void Stop();
	double Clock() const;
	FAudioDevice* Device() const;
	ADVKKnight* K;
	FCounts N;
	FString Dir;
	FString Events, Frames;
	double Clock0 = 0.0;
	bool bRecording = false;
	FDelegateHandle Post;
};
