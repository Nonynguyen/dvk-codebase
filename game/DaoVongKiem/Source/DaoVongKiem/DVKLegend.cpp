#include "DVKLegend.h"
#include "DVKKnight.h"
#include "DVKWeather.h"
#include "GameFramework/InputDeviceSubsystem.h"
#include "GameFramework/InputSettings.h"
#include "GameFramework/PlayerController.h"
#include "InputCoreTypes.h"
#include "Styling/CoreStyle.h"
#include "Brushes/SlateRoundedBoxBrush.h"
#include "Widgets/Layout/SBorder.h"
#include "Widgets/Layout/SBox.h"
#include "Widgets/SBoxPanel.h"
#include "Widgets/SOverlay.h"
#include "Widgets/Text/STextBlock.h"

namespace
{
	struct FChip { const TCHAR* Text; TArray<FKey> Keys; FLinearColor Ink = FLinearColor::White; };
	enum class EOpt : uint8 { None, Mouse, PadY, PadX, Weather };
	struct FRow { TArray<FChip> Chips; const TCHAR* Label; EOpt Opt = EOpt::None; };

	FText OptText(const APlayerController* PC, const TCHAR* Label, EOpt Opt)
	{
		const ADVKKnight* K = PC ? Cast<ADVKKnight>(PC->GetPawn()) : nullptr;
		if (Opt == EOpt::None || !K) { return FText::FromString(Label); }
		if (Opt == EOpt::Weather)
		{
			const UDVKWeather* W = K->GetWorld()->GetSubsystem<UDVKWeather>();
			return FText::FromString(W ? FString::Printf(TEXT("%s: %s"), Label, W->Label()) : FString(Label));
		}
		if (Opt == EOpt::Mouse) { return FText::FromString(FString::Printf(TEXT("%s: %d%%"), Label, FMath::RoundToInt(K->MouseScale * 100.f))); }
		return FText::FromString(FString::Printf(TEXT("%s: %s"), Label, (Opt == EOpt::PadY ? K->bInvertPadY : K->bInvertPadX) ? TEXT("Bật") : TEXT("Tắt")));
	}

	const FSlateBrush* Panel() { static const FSlateRoundedBoxBrush B(FLinearColor(0.012f, 0.016f, 0.024f, 0.72f), 10.f); return &B; }
	const FSlateBrush* ChipOff() { static const FSlateRoundedBoxBrush B(FLinearColor(0.07f, 0.085f, 0.11f, 0.95f), 6.f, FLinearColor(0.35f, 0.4f, 0.48f, 1.f), 1.f); return &B; }
	const FSlateBrush* ChipOn() { static const FSlateRoundedBoxBrush B(FLinearColor(0.85f, 0.55f, 0.12f, 1.f), 6.f, FLinearColor(1.f, 0.85f, 0.5f, 1.f), 1.f); return &B; }

	const TArray<FRow>& RowsSword(bool bPad)
	{
		const FLinearColor Green(0.25f, 0.85f, 0.3f), Blue(0.25f, 0.55f, 1.f), Yellow(1.f, 0.75f, 0.1f);
		static const TArray<FRow> Pad = {
			{ { { TEXT("Cần trái"), { EKeys::Gamepad_LeftStick_Up, EKeys::Gamepad_LeftStick_Down, EKeys::Gamepad_LeftStick_Left, EKeys::Gamepad_LeftStick_Right } } }, TEXT("Đi") },
			{ { { TEXT("RT"), { EKeys::Gamepad_RightTrigger } }, { TEXT("LB"), { EKeys::Gamepad_LeftShoulder } } }, TEXT("Giữ để chạy") },
			{ { { TEXT("Cần phải"), { EKeys::Gamepad_RightStick_Up, EKeys::Gamepad_RightStick_Down, EKeys::Gamepad_RightStick_Left, EKeys::Gamepad_RightStick_Right } } }, TEXT("Xoay camera") },
			{ { { TEXT("X"), { EKeys::Gamepad_FaceButton_Left }, Blue } }, TEXT("Chém, bấm liên tục: 4 đòn") },
			{ { { TEXT("Y"), { EKeys::Gamepad_FaceButton_Top }, Yellow } }, TEXT("Chém mạnh") },
			{ { { TEXT("A"), { EKeys::Gamepad_FaceButton_Bottom }, Green } }, TEXT("Nhảy") },
			{ { { TEXT("B"), { EKeys::Gamepad_FaceButton_Right }, FLinearColor(1.f, 0.25f, 0.2f) } }, TEXT("Lướt né theo cần trái, 8 hướng") },
			{ { { TEXT("D-pad ↓"), { EKeys::Gamepad_DPad_Down } } }, TEXT("Chống kiếm, nhấc kiếm") },
			{ { { TEXT("View"), { EKeys::Gamepad_Special_Left } } }, TEXT("Quay chậm") },
			{ { { TEXT("D-pad ↑"), { EKeys::Gamepad_DPad_Up } } }, TEXT("Đảo camera lên xuống"), EOpt::PadY },
			{ { { TEXT("D-pad →"), { EKeys::Gamepad_DPad_Right } } }, TEXT("Đảo camera trái phải"), EOpt::PadX },
			{ { { TEXT("D-pad ←"), { EKeys::Gamepad_DPad_Left } } }, TEXT("Đổi thời tiết"), EOpt::Weather },
			{ { { TEXT("Menu"), { EKeys::Gamepad_Special_Right } } }, TEXT("Ẩn, hiện bảng này") } };
		static const TArray<FRow> Kb = {
			{ { { TEXT("W"), { EKeys::W } }, { TEXT("A"), { EKeys::A } }, { TEXT("S"), { EKeys::S } }, { TEXT("D"), { EKeys::D } } }, TEXT("Đi") },
			{ { { TEXT("Shift"), { EKeys::LeftShift, EKeys::RightShift } } }, TEXT("Giữ để chạy") },
			{ { { TEXT("Chuột"), {} } }, TEXT("Xoay camera") },
			{ { { TEXT("Chuột trái"), { EKeys::LeftMouseButton } } }, TEXT("Chém, bấm liên tục: 4 đòn") },
			{ { { TEXT("Chuột phải"), { EKeys::RightMouseButton } } }, TEXT("Chém mạnh") },
			{ { { TEXT("Phím cách"), { EKeys::SpaceBar } } }, TEXT("Nhảy") },
			{ { { TEXT("Q"), { EKeys::Q } }, { TEXT("Ctrl"), { EKeys::LeftControl } } }, TEXT("Lướt né theo WASD, 8 hướng") },
			{ { { TEXT("F"), { EKeys::F } } }, TEXT("Chống kiếm, nhấc kiếm") },
			{ { { TEXT("Caps Lock"), { EKeys::CapsLock } } }, TEXT("Bật, tắt lửa vũ khí") },
			{ { { TEXT("R"), { EKeys::R } } }, TEXT("Đổi thời tiết"), EOpt::Weather },
			{ { { TEXT("T"), { EKeys::T } } }, TEXT("Quay chậm") },
			{ { { TEXT("-"), { EKeys::Hyphen, EKeys::Subtract } }, { TEXT("+"), { EKeys::Equals, EKeys::Add } } }, TEXT("Tốc độ chuột"), EOpt::Mouse },
			{ { { TEXT("H"), { EKeys::H } } }, TEXT("Ẩn, hiện bảng này") },
			{ { { TEXT("Esc"), { EKeys::Escape } } }, TEXT("Thoát") } };
		return bPad ? Pad : Kb;
	}

	const TArray<FRow>& RowsSpear(bool bPad)
	{
		const FLinearColor Blue(0.25f, 0.55f, 1.f), Yellow(1.f, 0.75f, 0.1f);
		static const TArray<FRow> Pad = {
			{ { { TEXT("Cần trái"), { EKeys::Gamepad_LeftStick_Up, EKeys::Gamepad_LeftStick_Down, EKeys::Gamepad_LeftStick_Left, EKeys::Gamepad_LeftStick_Right } } }, TEXT("Đi") },
			{ { { TEXT("RT"), { EKeys::Gamepad_RightTrigger } }, { TEXT("LB"), { EKeys::Gamepad_LeftShoulder } } }, TEXT("Giữ để chạy") },
			{ { { TEXT("Cần phải"), { EKeys::Gamepad_RightStick_Up, EKeys::Gamepad_RightStick_Down, EKeys::Gamepad_RightStick_Left, EKeys::Gamepad_RightStick_Right } } }, TEXT("Xoay camera") },
			{ { { TEXT("X"), { EKeys::Gamepad_FaceButton_Left }, Blue } }, TEXT("Đánh thường, bấm liên tục: 3 đòn") },
			{ { { TEXT("Y"), { EKeys::Gamepad_FaceButton_Top }, Yellow } }, TEXT("Đánh mạnh (đòn 4), nối được giữa chuỗi") },
			{ { { TEXT("B"), { EKeys::Gamepad_FaceButton_Right }, FLinearColor(1.f, 0.25f, 0.2f) } }, TEXT("Né theo cần trái") },
			{ { { TEXT("D-pad ↓"), { EKeys::Gamepad_DPad_Down } } }, TEXT("Cắm giáo nghỉ, nhấc giáo") },
			{ { { TEXT("View"), { EKeys::Gamepad_Special_Left } } }, TEXT("Quay chậm") },
			{ { { TEXT("D-pad ↑"), { EKeys::Gamepad_DPad_Up } } }, TEXT("Đảo camera lên xuống"), EOpt::PadY },
			{ { { TEXT("D-pad →"), { EKeys::Gamepad_DPad_Right } } }, TEXT("Đảo camera trái phải"), EOpt::PadX },
			{ { { TEXT("D-pad ←"), { EKeys::Gamepad_DPad_Left } } }, TEXT("Đổi thời tiết"), EOpt::Weather },
			{ { { TEXT("Menu"), { EKeys::Gamepad_Special_Right } } }, TEXT("Ẩn, hiện bảng này") } };
		static const TArray<FRow> Kb = {
			{ { { TEXT("W"), { EKeys::W } }, { TEXT("A"), { EKeys::A } }, { TEXT("S"), { EKeys::S } }, { TEXT("D"), { EKeys::D } } }, TEXT("Đi") },
			{ { { TEXT("Shift"), { EKeys::LeftShift, EKeys::RightShift } } }, TEXT("Giữ để chạy") },
			{ { { TEXT("Chuột"), {} } }, TEXT("Xoay camera") },
			{ { { TEXT("Chuột trái"), { EKeys::LeftMouseButton } } }, TEXT("Đánh thường, bấm liên tục: 3 đòn") },
			{ { { TEXT("Chuột phải"), { EKeys::RightMouseButton } } }, TEXT("Đánh mạnh (đòn 4), nối được giữa chuỗi") },
			{ { { TEXT("Q"), { EKeys::Q } }, { TEXT("Ctrl"), { EKeys::LeftControl } } }, TEXT("Né theo WASD") },
			{ { { TEXT("F"), { EKeys::F } } }, TEXT("Cắm giáo nghỉ, nhấc giáo") },
			{ { { TEXT("R"), { EKeys::R } } }, TEXT("Đổi thời tiết"), EOpt::Weather },
			{ { { TEXT("T"), { EKeys::T } } }, TEXT("Quay chậm") },
			{ { { TEXT("-"), { EKeys::Hyphen, EKeys::Subtract } }, { TEXT("+"), { EKeys::Equals, EKeys::Add } } }, TEXT("Tốc độ chuột"), EOpt::Mouse },
			{ { { TEXT("H"), { EKeys::H } } }, TEXT("Ẩn, hiện bảng này") },
			{ { { TEXT("Esc"), { EKeys::Escape } } }, TEXT("Thoát") } };
		return bPad ? Pad : Kb;
	}
}

bool SDVKLegend::IsPad() const
{
	const UInputDeviceSubsystem* Sub = UInputDeviceSubsystem::Get();
	return Sub && Player.IsValid() && Sub->GetMostRecentlyUsedHardwareDevice(Player->GetPlatformUserId()).PrimaryDeviceType == EHardwareDevicePrimaryType::Gamepad;
}

TSharedRef<SWidget> SDVKLegend::MakePanel(bool bPad)
{
	const TSharedRef<SVerticalBox> Box = SNew(SVerticalBox);
	const ADVKKnight* Knight = Player.IsValid() ? Cast<ADVKKnight>(Player->GetPawn()) : nullptr;
	for (const FRow& R : Knight && Knight->HasSpear() ? RowsSpear(bPad) : RowsSword(bPad))
	{
		const TSharedRef<SHorizontalBox> Chips = SNew(SHorizontalBox);
		for (const FChip& C : R.Chips)
		{
			const TArray<FKey> Keys = C.Keys;
			TWeakObjectPtr<APlayerController> P = Player;
			auto Down = [P, Keys] { return P.IsValid() && Keys.ContainsByPredicate([&P](const FKey& K) { return P->IsInputKeyDown(K); }); };
			const FLinearColor Ink = C.Ink;
			Chips->AddSlot().AutoWidth().Padding(0.f, 0.f, 4.f, 0.f)
			[
				SNew(SBorder).Padding(FMargin(9.f, 3.f)).HAlign(HAlign_Center)
				.BorderImage_Lambda([Down] { return Down() ? ChipOn() : ChipOff(); })
				[
					SNew(STextBlock).Text(FText::FromString(C.Text)).Font(FCoreStyle::GetDefaultFontStyle("Bold", 12))
					.ColorAndOpacity_Lambda([Down, Ink] { return FSlateColor(Down() ? FLinearColor(0.02f, 0.02f, 0.02f) : Ink); })
				]
			];
		}
		Box->AddSlot().AutoHeight().Padding(0.f, 3.f)
		[
			SNew(SHorizontalBox)
			+ SHorizontalBox::Slot().AutoWidth().VAlign(VAlign_Center) [ SNew(SBox).WidthOverride(150.f) [ Chips ] ]
			+ SHorizontalBox::Slot().AutoWidth().VAlign(VAlign_Center)
			[ SNew(STextBlock).Text_Lambda([P = Player, Label = R.Label, Opt = R.Opt] { return OptText(P.Get(), Label, Opt); }).Font(FCoreStyle::GetDefaultFontStyle("Regular", 13)).ColorAndOpacity(FLinearColor(0.92f, 0.94f, 0.97f)) ]
		];
	}
	return SNew(SBorder).BorderImage(Panel()).Padding(FMargin(16.f, 11.f))
		.Visibility_Lambda([this, bPad] { return IsPad() == bPad ? EVisibility::HitTestInvisible : EVisibility::Collapsed; }) [ Box ];
}

void SDVKLegend::Construct(const FArguments& Args)
{
	Player = Args._Player;
	SetVisibility(EVisibility::HitTestInvisible);
	ChildSlot.HAlign(HAlign_Left).VAlign(VAlign_Bottom).Padding(24.f)
	[
		SNew(SVerticalBox)
		+ SVerticalBox::Slot().AutoHeight() [ MakePanel(true) ]
		+ SVerticalBox::Slot().AutoHeight() [ MakePanel(false) ]
	];
}
