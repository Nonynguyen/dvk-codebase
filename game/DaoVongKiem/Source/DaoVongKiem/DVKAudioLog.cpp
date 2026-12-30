#include "DVKAudioLog.h"
#include "DVKKnight.h"
#include "DVKAnimInstance.h"
#include "DaoVongKiem.h"
#include "Animation/AnimMontage.h"
#include "Animation/AnimSequence.h"
#include "AudioDevice.h"
#include "Components/CapsuleComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "HAL/FileManager.h"
#include "Misc/CommandLine.h"
#include "Misc/FileHelper.h"
#include "Misc/Parse.h"
#include "Misc/Paths.h"

TUniquePtr<FDVKAudioLog> FDVKAudioLog::Make(ADVKKnight* InKnight, const FCounts& InCounts)
{
#if !UE_BUILD_SHIPPING
	if (FParse::Param(FCommandLine::Get(), TEXT("DVKRecord")))
	{
		FString D;
		if (!FParse::Value(FCommandLine::Get(), TEXT("DVKOut="), D)) { D = FPaths::ConvertRelativePathToFull(FPaths::ProjectSavedDir() / TEXT("DVKAm")); }
		return TUniquePtr<FDVKAudioLog>(new FDVKAudioLog(InKnight, InCounts, D));
	}
#endif
	return nullptr;
}

FDVKAudioLog::FDVKAudioLog(ADVKKnight* InKnight, const FCounts& InCounts, const FString& InDir) : K(InKnight), N(InCounts), Dir(InDir)
{
	Events = TEXT("khung,t_game,t_am,loai,am,clip,x,y,z,am_luong,cao_do,mat_nen,vung\n");
	Frames = TEXT("khung,gio_may,t_game,t_am,x,y,z_chan,toc_do,mlx,mly,mlz,mrx,mry,mrz,cao_ml,cao_mr,cao_cl,cao_cr,kx,ky,kz,montage,vi_tri,upper,upper_t,dem_buoc,don,dinh,ngat,vut,buoc,song,gio,la,giot\n");
	if (FAudioDevice* D = Device())
	{
		D->StartRecording(nullptr, 240.f);
		bRecording = true;
		Clock0 = Clock();
		UE_LOG(LogDVK, Display, TEXT("DVKTEST GHI AM: %s, %.0f Hz, che do %d (0 thoi gian thuc, 1 ngoai tuyen, 2 tat dinh)"), *Dir, D->GetSampleRate(), (int32)D->GetRenderMode());
	}
	else { UE_LOG(LogDVK, Error, TEXT("DVKTEST GHI AM: khong co thiet bi am, bo -nosound")); }
	Post = FWorldDelegates::OnWorldPostActorTick.AddRaw(this, &FDVKAudioLog::Frame);
}

FDVKAudioLog::~FDVKAudioLog()
{
	FWorldDelegates::OnWorldPostActorTick.Remove(Post);
	Stop();
}

FAudioDevice* FDVKAudioLog::Device() const { return K->GetWorld() ? K->GetWorld()->GetAudioDeviceRaw() : nullptr; }

double FDVKAudioLog::Clock() const
{
	const FAudioDevice* D = Device();
	if (!D) { return 0.0; }
	return (D->GetRenderMode() == Audio::EDeviceRenderMode::Realtime ? D->GetInterpolatedAudioClock() : D->GetAudioClock()) - Clock0; // bản nội suy dùng đồng hồ tường, sai khi dựng ngoài tuyến
}

void FDVKAudioLog::Event(const TCHAR* Kind, const FString& Sound, FName Clip, const FVector& At, float Volume, float Pitch, const FString& Ground, int32 Zone)
{
	Events += FString::Printf(TEXT("%llu,%.4f,%.4f,%s,%s,%s,%.0f,%.0f,%.0f,%.3f,%.4f,%s,P%02d\n"), GFrameCounter, K->GetWorld()->GetTimeSeconds(), Clock(), Kind, *Sound, Clip.IsNone() ? TEXT("") : *Clip.ToString(),
		At.X, At.Y, At.Z, Volume, Pitch, *Ground, Zone + 1);
}

// Cuối khung: tư thế và bộ đếm đã xong, đúng bằng cái sẽ hiện trên màn hình.
void FDVKAudioLog::Frame(UWorld* World, ELevelTick, float)
{
	if (World != K->GetWorld()) { return; }
	const USkeletalMeshComponent* M = K->GetMesh();
	FCollisionQueryParams P(SCENE_QUERY_STAT(DVKLog), true, K);
	const auto Above = [&](const FVector& B) { FHitResult H; return World->LineTraceSingleByChannel(H, B + FVector(0, 0, 40.f), B - FVector(0, 0, 150.f), ECC_Visibility, P) ? (float)(B.Z - H.ImpactPoint.Z) : -999.f; };
	const FVector L = M->GetSocketLocation(TEXT("ball_l")), R = M->GetSocketLocation(TEXT("ball_r")), Pos = K->GetActorLocation();
	const UStaticMesh* SM = K->GetSword()->GetStaticMesh();
	const FVector Tip = K->GetSword()->GetComponentTransform().TransformPosition(FVector(0, 0, SM ? SM->GetBoundingBox().Max.Z : 0.0));
	FString Clip, Upper; float At = 0.f, UpT = 0.f; int32 Count = 0;
	if (const UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(M->GetAnimInstance()))
	{
		Count = AI->StepCount;
		if (AI->Upper) { Upper = AI->Upper->GetName(); UpT = AI->UpperTime; }
		if (const UAnimMontage* Mo = AI->GetCurrentActiveMontage())
		{
			At = AI->Montage_GetPosition(Mo);
			const UAnimSequenceBase* Seq = Mo->SlotAnimTracks.Num() && Mo->SlotAnimTracks[0].AnimTrack.AnimSegments.Num() ? Mo->SlotAnimTracks[0].AnimTrack.AnimSegments[0].GetAnimReference().Get() : nullptr;
			Clip = GetNameSafe(Seq);
		}
	}
	const double Now = (FDateTime::UtcNow() - FDateTime(1970, 1, 1)).GetTotalSeconds();
	Frames += FString::Printf(TEXT("%llu,%.3f,%.4f,%.4f,%.1f,%.1f,%.1f,%.1f,"), GFrameCounter, Now, World->GetTimeSeconds(), Clock(), Pos.X, Pos.Y, Pos.Z - K->GetCapsuleComponent()->GetScaledCapsuleHalfHeight(), K->GetVelocity().Size2D());
	Frames += FString::Printf(TEXT("%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.2f,%.1f,%.1f,%.1f,"), L.X, L.Y, L.Z, R.X, R.Y, R.Z, Above(L), Above(R), Above(M->GetSocketLocation(TEXT("foot_l"))), Above(M->GetSocketLocation(TEXT("foot_r"))), Tip.X, Tip.Y, Tip.Z);
	Frames += FString::Printf(TEXT("%s,%.4f,%s,%.4f,%d,%d,%d,%d,%d,%d,%.4f,%.4f,%.4f,%.4f\n"), *Clip, At, *Upper, UpT, Count, K->SlashStarts, K->SlashPeaks, K->SlashInterrupts, *N.Whooshes, *N.Footsteps, N.Beds[0], N.Beds[1], N.Beds[2], N.Beds[3]);
}

void FDVKAudioLog::Stop()
{
	if (!bRecording) { return; }
	bRecording = false;
	IFileManager::Get().MakeDirectory(*Dir, true);
	const auto Enc = FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM;
	FFileHelper::SaveStringToFile(Events, *(Dir / TEXT("am_su_kien.csv")), Enc);
	FFileHelper::SaveStringToFile(Frames, *(Dir / TEXT("am_khung.csv")), Enc);
	FAudioDevice* D = Device();
	if (!D) { UE_LOG(LogDVK, Error, TEXT("DVKTEST GHI AM: thiet bi am da dong truoc khi luu")); return; }
	float Ch = 0.f, Rate = 0.f;
	const auto& Buf = D->StopRecording(nullptr, Ch, Rate);
	const uint32 Bytes = Buf.Num() * sizeof(float), C = (uint32)Ch, Hz = (uint32)Rate;
	// Tự ghi WAV float: hàm có sẵn của engine ép về 16 bit nên cắt mất phần vượt 0 dBFS.
	struct { ANSICHAR Riff[4] = { 'R', 'I', 'F', 'F' }; uint32 Size; ANSICHAR Wave[8] = { 'W', 'A', 'V', 'E', 'f', 'm', 't', ' ' }; uint32 FmtLen = 16; uint16 Tag = 3, Chan; uint32 Rate, ByteRate; uint16 Block, Bits = 32; ANSICHAR Data[4] = { 'd', 'a', 't', 'a' }; uint32 Len; } H;
	static_assert(sizeof(H) == 44);
	H.Size = 36 + Bytes; H.Chan = (uint16)C; H.Rate = Hz; H.ByteRate = Hz * C * 4; H.Block = (uint16)(C * 4); H.Len = Bytes;
	TArray64<uint8> File;
	File.Append((const uint8*)&H, sizeof(H));
	File.Append((const uint8*)Buf.GetData(), Bytes);
	const bool bOk = Buf.Num() > 0 && FFileHelper::SaveArrayToFile(File, *(Dir / TEXT("am_tong.wav")));
	UE_LOG(LogDVK, Display, TEXT("DVKTEST GHI AM: luu %s, %.2f s, %u kenh, %u Hz"), bOk ? TEXT("xong") : TEXT("LOI"), C && Hz ? Buf.Num() / (float)(C * Hz) : 0.f, C, Hz);
}
