#include "DVKEditorTools.h"
#include "Animation/AnimMontage.h"
#include "Animation/AnimSequence.h"
#include "Animation/Skeleton.h"

int32 UDVKEditorTools::SetTranslationRetargetAnimation(USkeleton* Skeleton, const TArray<FName>& Bones)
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

void UDVKEditorTools::SyncMontage(UAnimMontage* Montage, UAnimSequence* Sequence)
{
#if WITH_EDITOR
	if (!Montage || !Sequence) { return; }
	Montage->Modify();
	const float Len = Sequence->GetPlayLength();
	Montage->SlotAnimTracks.SetNum(1);
	Montage->SlotAnimTracks[0].SlotName = TEXT("DefaultSlot");
	TArray<FAnimSegment>& Segs = Montage->SlotAnimTracks[0].AnimTrack.AnimSegments;
	Segs.SetNum(1);
	Segs[0].SetAnimReference(Sequence, true);
	Segs[0].StartPos = 0.f;
	Segs[0].AnimStartTime = 0.f;
	Segs[0].AnimEndTime = Len;
	Segs[0].AnimPlayRate = 1.f;
	Segs[0].LoopingCount = 1;
	Montage->SetCompositeLength(Len);
	Montage->PostEditChange();
	Montage->MarkPackageDirty();
#endif
}
