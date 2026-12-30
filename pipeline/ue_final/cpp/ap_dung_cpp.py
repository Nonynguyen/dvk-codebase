# -*- coding: utf-8 -*-
"""Bản vá C++ để game dùng bộ V2 và tốc độ 180/320. Python thường, KHÔNG cần UE.
    python cpp/ap_dung_cpp.py             thử khô: kiểm chỗ vá khớp mã hiện tại, ghi ket_qua/cpp.diff, KHÔNG sửa dự án
    python cpp/ap_dung_cpp.py --ghi       sửa mã trong game/DaoVongKiem/Source, bản cũ chép vào cpp/sao_luu/<giờ>/
    python cpp/ap_dung_cpp.py --hoan-tac  chép lại bản sao lưu gần nhất
Đóng UnrealEditor trước khi --ghi, rồi chạy pipeline/ue_build.bat. CHƯA biên dịch lần nào."""
import sys, os, glob, shutil, difflib, datetime
sys.dont_write_bytecode = True
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
O = os.path.dirname(os.path.abspath(__file__)); GOC = os.path.dirname(os.path.dirname(os.path.dirname(O))); SRC = os.path.join(GOC, 'game/DaoVongKiem/Source/DaoVongKiem'); KQ = os.path.join(os.path.dirname(O), 'ket_qua')

VA = [
# ---- dữ liệu: DA_KnightSetup giữ mọi đường dẫn và tốc độ
('DVKKnightSetup.h', 'class UStaticMesh;\n', 'class UStaticMesh;\nclass USkeletalMesh;\nclass UAnimSequence;\nclass UAnimMontage;\n'),
('DVKKnightSetup.h', '	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float SlashPeakTime = -1.f;\n', '''	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float SlashPeakTime = -1.f;

	// Do pipeline/ue_final/b4_nhan_vat.py ghi. Trống thì ADVKKnight dùng tài nguyên mock.
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<USkeletalMesh> SkeletalMesh;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> Sword;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UStaticMesh> Hair;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimSequence> Idle;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimSequence> Walk;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimSequence> Run;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimMontage> SlashMontage;
	/** Chém khi đang đi hoặc chạy; trống thì dùng SlashMontage. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") TObjectPtr<UAnimMontage> SlashMoveMontage;
	/** Tốc độ nhân vật trong game, cm/s; <=0: giữ mặc định của ADVKKnight. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float WalkSpeed = 0.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float RunSpeed = 0.f;
	/** Tốc độ mà clip được làm ra (anim_info.json); <=0: phát clip ở tốc độ gốc. Play rate = tốc độ game / tốc độ clip. */
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float WalkClipSpeed = 0.f;
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "DVK") float RunClipSpeed = 0.f;
'''),
# ---- nhịp bước theo quãng đường thật của clip
('DVKAnimInstance.h', '	float RunSpeed = 420.f;\n	float Speed = 0.f;\n', '	float RunSpeed = 420.f;\n	float WalkClipSpeed = 0.f;\n	float RunClipSpeed = 0.f;\n	float Speed = 0.f;\n'),
('DVKAnimInstance.h', '	float RunSpeed = 420.f;\n	float SmoothedSpeed = 0.f;\n', '	float RunSpeed = 420.f;\n	float WalkClipSpeed = 0.f;\n	float RunClipSpeed = 0.f;\n	float SmoothedSpeed = 0.f;\n'),
('DVKAnimInstance.cpp', '	Phase = FMath::Frac(Phase + Dt * FMath::Lerp(WalkRate, RunRate, A) * Low);\n', '''	float Rate = FMath::Lerp(WalkRate, RunRate, A) * Low;
	if (WalkClipSpeed > 0.f && RunClipSpeed > 0.f)
	{
		// Quãng đường một vòng bước của clip (cm). Vòng/giây = tốc độ thật / quãng đường, nên chân không trượt ở mọi tốc độ.
		const float Stride = FMath::Lerp(WalkClipSpeed / WalkRate, RunClipSpeed / RunRate, A);
		Rate = FMath::Max(Speed / FMath::Max(Stride, 1.f), 0.35f * WalkRate);
	}
	Phase = FMath::Frac(Phase + Dt * Rate);
'''),
('DVKAnimInstance.cpp', '	Loco.RunSpeed = A->RunSpeed;\n', '	Loco.RunSpeed = A->RunSpeed;\n	Loco.WalkClipSpeed = A->WalkClipSpeed;\n	Loco.RunClipSpeed = A->RunClipSpeed;\n'),
# ---- nhân vật
('DVKKnight.h', '	UPROPERTY(Transient) TObjectPtr<UAnimMontage> SlashMontage;\n', '	UPROPERTY(Transient) TObjectPtr<UAnimMontage> SlashMontage;\n	UPROPERTY(Transient) TObjectPtr<UAnimMontage> SlashMoveMontage;\n	UPROPERTY(Transient) TObjectPtr<UAnimMontage> ActiveSlash;\n'),
('DVKKnight.cpp', '''	USkeletalMeshComponent* M = GetMesh();
	if (USkeletalMesh* SK = TryLoad<USkeletalMesh>(P_Mesh))
	{
''', '''	USkeletalMeshComponent* M = GetMesh();
	// Bộ hoàn thiện nằm ở /Game/DVK/V2; thêm -DVKMock vào dòng lệnh để so với mock.
	if (!FParse::Param(FCommandLine::Get(), TEXT("DVKMock")))
	{
		Setup = LoadObject<UDVKKnightSetup>(nullptr, TEXT("/Game/DVK/V2/Character/DA_KnightSetup.DA_KnightSetup"), nullptr, LOAD_NoWarn | LOAD_Quiet);
	}
	if (!Setup || !Setup->SkeletalMesh)
	{
		Setup = LoadObject<UDVKKnightSetup>(nullptr, TEXT("/Game/DVK/Character/DA_KnightSetup.DA_KnightSetup"), nullptr, LOAD_NoWarn | LOAD_Quiet);
	}
	const UDVKKnightSetup* S2 = Setup && Setup->SkeletalMesh ? Setup.Get() : nullptr;
	if (S2 && S2->WalkSpeed > 0.f) { WalkSpeed = S2->WalkSpeed; }
	if (S2 && S2->RunSpeed > 0.f) { RunSpeed = S2->RunSpeed; }
	UE_LOG(LogDVK, Display, TEXT("Bo nhan vat: %s, di %.0f chay %.0f cm/s"), S2 ? *S2->GetPathName() : TEXT("mock"), WalkSpeed, RunSpeed);
	if (USkeletalMesh* SK = S2 ? S2->SkeletalMesh.Get() : TryLoad<USkeletalMesh>(P_Mesh))
	{
'''),
('DVKKnight.cpp', '''			AI->Idle = TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Idle.AS_Idle"));
			AI->Walk = TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Walk.AS_Walk"));
			AI->Run  = TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Run.AS_Run"));
''', '''			// Không trộn clip mock (74 xương) vào lưới V2.
			AI->Idle = S2 ? S2->Idle.Get() : TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Idle.AS_Idle"));
			AI->Walk = S2 ? S2->Walk.Get() : TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Walk.AS_Walk"));
			AI->Run  = S2 ? S2->Run.Get()  : TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Run.AS_Run"));
			AI->WalkClipSpeed = S2 ? S2->WalkClipSpeed : 0.f;
			AI->RunClipSpeed = S2 ? S2->RunClipSpeed : 0.f;
'''),
('DVKKnight.cpp', '''	SlashMontage = TryLoad<UAnimMontage>(P_Slash);
	if (!SlashMontage && bRealMesh)
''', '''	SlashMontage = S2 ? S2->SlashMontage.Get() : TryLoad<UAnimMontage>(P_Slash);
	SlashMoveMontage = S2 ? S2->SlashMoveMontage.Get() : nullptr;
	if (!S2 && !SlashMontage && bRealMesh)
'''),
('DVKKnight.cpp', '	if (UStaticMesh* S = TryLoad<UStaticMesh>(P_Sword))\n', '	if (UStaticMesh* S = S2 && S2->Sword ? S2->Sword.Get() : TryLoad<UStaticMesh>(P_Sword))\n'),
('DVKKnight.cpp', '	if (UStaticMesh* H = TryLoad<UStaticMesh>(P_Hair))\n', '	if (UStaticMesh* H = S2 && S2->Hair ? S2->Hair.Get() : TryLoad<UStaticMesh>(P_Hair))\n'),
('DVKKnight.cpp', '	Setup = LoadObject<UDVKKnightSetup>(nullptr, TEXT("/Game/DVK/Character/DA_KnightSetup.DA_KnightSetup"), nullptr, LOAD_NoWarn | LOAD_Quiet);\n	if (Setup && bRealMesh)\n', '	if (Setup && bRealMesh)\n'),
('DVKKnight.cpp', '''	bSlashing = true;
	GetCharacterMovement()->StopMovementImmediately();
''', '''	bSlashing = true;
	ActiveSlash = SlashMoveMontage && GetVelocity().Size2D() > 10.f ? SlashMoveMontage : SlashMontage;
	GetCharacterMovement()->StopMovementImmediately();
'''),
('DVKKnight.cpp', '	const float Len = AI->Montage_Play(SlashMontage);\n', '	const float Len = AI->Montage_Play(ActiveSlash);\n'),
('DVKKnight.cpp', '	AI->Montage_SetEndDelegate(End, SlashMontage);\n', '	AI->Montage_SetEndDelegate(End, ActiveSlash);\n'),
('DVKKnight.cpp', '{ AI->Montage_Stop(0.05f, SlashMontage); }\n', '{ AI->Montage_Stop(0.05f, ActiveSlash); }\n'),
# ---- đặt Translation Retargeting, việc Python không làm được
('DVKEditorTools.h', 'class UAnimSequence;\n', 'class UAnimSequence;\nclass USkeleton;\n'),
('DVKEditorTools.h', '	static void SyncMontage(UAnimMontage* Montage, UAnimSequence* Sequence);\n', '''	static void SyncMontage(UAnimMontage* Montage, UAnimSequence* Sequence);

	/** Đặt Translation Retargeting = Animation cho các xương nêu tên. Trả về số xương đã đặt. */
	UFUNCTION(BlueprintCallable, Category = "DVK")
	static int32 SetTranslationRetargetAnimation(USkeleton* Skeleton, const TArray<FName>& Bones);
'''),
('DVKEditorTools.cpp', '#include "Animation/AnimSequence.h"\n', '#include "Animation/AnimSequence.h"\n#include "Animation/Skeleton.h"\n'),
('DVKEditorTools.cpp', 'void UDVKEditorTools::SyncMontage(', '''int32 UDVKEditorTools::SetTranslationRetargetAnimation(USkeleton* Skeleton, const TArray<FName>& Bones)
{
	int32 N = 0;
#if WITH_EDITOR
	if (!Skeleton) { return N; }
	Skeleton->Modify();
	for (const FName& B : Bones)
	{
		const int32 I = Skeleton->GetReferenceSkeleton().FindBoneIndex(B);
		if (I == INDEX_NONE) { continue; }
		Skeleton->SetBoneTranslationRetargetingMode(I, EBoneTranslationRetargetingMode::Animation, false);
		++N;
	}
	Skeleton->MarkPackageDirty();
#endif
	return N;
}

void UDVKEditorTools::SyncMontage('''),
]

def doc(f):
    with open(f, 'rb') as h: b = h.read()
    s = b.decode('utf-8-sig'); return s.replace('\r\n', '\n'), b'\r\n' in b, b.startswith(b'\xef\xbb\xbf')
def main():
    if '--hoan-tac' in sys.argv:
        ds = sorted(glob.glob(os.path.join(O, 'sao_luu', '*')))
        if not ds: print('chưa có bản sao lưu'); return 1
        for f in glob.glob(os.path.join(ds[-1], '*')): shutil.copy2(f, SRC); print('khôi phục', os.path.basename(f))
        return 0
    cu, moi, hong, roi = {}, {}, 0, 0
    for f, a, b in VA:
        if f not in cu: cu[f] = doc(os.path.join(SRC, f)); moi[f] = cu[f][0]
        if b in moi[f] and (moi[f].count(a) == b.count(a) or a not in moi[f]): roi += 1; continue      # đã vá
        if moi[f].count(a) != 1: hong += 1; print('KHÔNG KHỚP %s (%d chỗ): %s' % (f, moi[f].count(a), a.strip().split('\n')[0][:90])); continue
        moi[f] = moi[f].replace(a, b)
    d = ''.join(''.join(difflib.unified_diff(cu[f][0].splitlines(True), moi[f].splitlines(True), 'cu/'+f, 'moi/'+f)) for f in moi)
    os.makedirs(KQ, exist_ok=True)
    with open(os.path.join(KQ, 'cpp.diff'), 'w', encoding='utf-8', newline='\n') as h: h.write(d)
    print('%d chỗ vá: %d mới, %d đã có, %d không khớp. Xem ket_qua/cpp.diff' % (len(VA), len(VA)-roi-hong, roi, hong))
    if hong: print('Mã đã đổi so với lúc soạn, không ghi gì.'); return 1
    if '--ghi' not in sys.argv: print('Thử khô, chưa sửa dự án.'); return 0
    if not d: print('Không có gì để ghi.'); return 0
    l = os.path.join(O, 'sao_luu', datetime.datetime.now().strftime('%Y%m%d_%H%M%S')); os.makedirs(l)
    for f in moi:
        if moi[f] == cu[f][0]: continue
        shutil.copy2(os.path.join(SRC, f), l); s = moi[f].replace('\n', '\r\n') if cu[f][1] else moi[f]
        with open(os.path.join(SRC, f), 'wb') as h: h.write((b'\xef\xbb\xbf' if cu[f][2] else b'')+s.encode('utf-8'))
        print('đã sửa', f)
    print('Bản cũ ở', l); return 0
if __name__ == '__main__': sys.exit(main())
