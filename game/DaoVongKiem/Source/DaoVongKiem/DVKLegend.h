#pragma once
#include "CoreMinimal.h"
#include "Widgets/SCompoundWidget.h"

class APlayerController;

/** Bảng phím ở góc dưới trái. Tự đổi giữa bàn phím và tay cầm theo thiết bị vừa dùng; nút đang bấm thì sáng lên. */
class SDVKLegend : public SCompoundWidget
{
public:
	SLATE_BEGIN_ARGS(SDVKLegend) {}
		SLATE_ARGUMENT(TWeakObjectPtr<APlayerController>, Player)
	SLATE_END_ARGS()

	void Construct(const FArguments& Args);

private:
	TSharedRef<SWidget> MakePanel(bool bPad);
	bool IsPad() const;
	TWeakObjectPtr<APlayerController> Player;
};
