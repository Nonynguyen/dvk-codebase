#pragma once
#include "CoreMinimal.h"
#include "DVKElementFX.h"
#include "Templates/Function.h"
#include "Templates/UniquePtr.h"

class AActor;
class UMeshComponent;

/** Nhịp một đòn: 1,12 lúc lấy đà, nén ngay trước cú vung, vung nhanh, ghim dáng cuối. Tốc độ là số lần nhanh hơn clip; khoảng tính bằng khung 30/giây. */
struct FDVKBeat
{
	float WindFrom = 3.f, WindTo = 0.3f, Wind = 0.74f; // nén từ Cut - WindFrom tới Cut - WindTo
	float Swing = 1.45f;                               // tới End
	float HoldFor = 2.5f, HoldRate = 0.62f;            // sau End
};

/** Mốc của một đòn, đơn vị khung 30/giây trong clip. Trail: bắt đầu có vệt, Cut: bắt đầu vung, Peak: mũi ở trước mặt, End: hết cú vung. */
struct FDVKStrike
{
	const TCHAR* Clip;
	float Trail, Cut, Peak, End;
	float Power, Hold, Pitch; // lực (rung, sáng, tiếng); khựng, giây; cao độ tiếng xé
	bool bStomp;              // đòn kết: thêm tiếng dập, bụi chân, giật khung hình
	int32 Id;                 // nhát nào trong FDVKElementSet::Strikes
	FDVKBeat Beat;
};

struct FDVKSoundFile { const TCHAR* Group; const TCHAR* File; };

/** Một nguyên tố đã chỉnh cho một vũ khí. */
struct FDVKElementSet
{
	const TCHAR* Name;
	TFunction<TUniquePtr<FDVKElementFX>(AActor*, UMeshComponent*)> Make;
	TArray<FDVKElementStrike> Strikes;
	TArray<FDVKSoundFile> Sounds; // chay: lúc bật; vu<Id>: từng nhát
	float WhooshPeak = 0.18f;     // giây từ đầu tệp vu tới đỉnh tiếng
	float RunLength = 2.2f;       // tệp chay dựng cho mấy giây lan
};

/** Mọi thứ riêng của một vũ khí. Thêm vũ khí: chép DVKWeaponFX_Kiem.cpp, thay số. Hướng dẫn: vfx/chung/docs/THEM_VU_KHI.md. */
struct FDVKWeaponFX
{
	const TCHAR* Name;
	FName Bone; // xương mà vũ khí gắn vào, trục Z dọc theo cán
	/** Gốc và mũi phần lưỡi, tính theo chiều cao lưới từ gốc toạ độ: Z = 1 là đỉnh lưới. Lưỡi lệch khỏi cán (rìu) thì thêm X, Y. */
	FVector Root, Tip;
	const TCHAR* AnimDir;
	TArray<FDVKStrike> Strikes;
	TArray<FDVKSoundFile> Sounds; // xe, dap, tan: có nguyên tố hay không cũng dùng
	FDVKElementSet Element;
};

const FDVKWeaponFX& DVKWeaponFX_Kiem();
