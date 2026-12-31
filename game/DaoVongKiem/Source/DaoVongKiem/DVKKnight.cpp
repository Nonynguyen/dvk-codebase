#include "DVKKnight.h"
#include "DVKAnimInstance.h"
#include "DVKKnightSetup.h"
#include "DVKAudio.h"
#include "DVKHeavyFX.h"
#include "DVKWeaponFX.h"
#include "DVKLegend.h"
#include "DVKWeather.h"
#include "DVKPhep.h"
#include "Engine/GameViewportClient.h"
#include "Misc/App.h"
#include "DaoVongKiem.h"
#include "Animation/AnimMontage.h"
#include "Animation/AnimSequence.h"
#include "Animation/Skeleton.h"
#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/LocalPlayer.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/StaticMesh.h"
#include "EnhancedInputComponent.h"
#include "EnhancedInputSubsystems.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/PlayerController.h"
#include "DVKSpringArm.h"
#include "InputAction.h"
#include "InputMappingContext.h"
#include "InputModifiers.h"
#include "Engine/Engine.h"
#include "Kismet/GameplayStatics.h"
#include "Kismet/KismetSystemLibrary.h"
#include "Misc/CommandLine.h"
#include "Misc/ConfigCacheIni.h"
#include "Misc/Parse.h"
#include "TimerManager.h"
#include "UObject/ConstructorHelpers.h"

namespace
{
	const TCHAR* P_Mesh   = TEXT("/Game/DVK/Character/SK_NuHiepSi.SK_NuHiepSi");
	const TCHAR* P_Sword  = TEXT("/Game/DVK/Environment/Weapons/SM_KiemVong.SM_KiemVong");
	const TCHAR* P_Hair   = TEXT("/Game/DVK/Character/SM_HairTemp.SM_HairTemp");
	const TCHAR* P_Slash  = TEXT("/Game/DVK/Anim/AM_Slash.AM_Slash");
	const TCHAR* P_SlashSeq = TEXT("/Game/DVK/Anim/AS_Slash.AS_Slash");
	const TCHAR* TestNames[] = { TEXT("AS_Slash"), TEXT("AS_SlashHeavy"), TEXT("AS_Jump"), TEXT("AS_SlashMove"), TEXT("AS_IdleToWalk"), TEXT("AS_WalkToIdle"),
		TEXT("AS_IdleToPlant"), TEXT("AS_IdlePlant"), TEXT("AS_PlantToIdle"), TEXT("AS_Idle") };

	template <class T> T* TryLoad(const TCHAR* Path)
	{
		T* Obj = LoadObject<T>(nullptr, Path, nullptr, LOAD_NoWarn | LOAD_Quiet);
		if (!Obj) { UE_LOG(LogDVK, Warning, TEXT("Thieu asset %s, dung hinh tam"), Path); }
		return Obj;
	}
}

ADVKKnight::ADVKKnight()
{
	PrimaryActorTick.bCanEverTick = true;
	GetCapsuleComponent()->InitCapsuleSize(34.f, 98.f);

	bUseControllerRotationYaw = bUseControllerRotationPitch = bUseControllerRotationRoll = false;
	UCharacterMovementComponent* Move = GetCharacterMovement();
	Move->bOrientRotationToMovement = true;
	Move->RotationRate = FRotator(0.f, 540.f, 0.f);
	Move->MaxWalkSpeed = WalkSpeed;
	Move->MaxAcceleration = 1400.f;
	Move->BrakingDecelerationWalking = 1400.f;
	Move->GroundFriction = 7.f;
	Move->MaxStepHeight = 45.f;
	Move->SetWalkableFloorAngle(50.f);
	Move->JumpZVelocity = 0.f;

	GetMesh()->SetRelativeLocationAndRotation(FVector(0, 0, -98.f), FRotator(0.f, -90.f, 0.f));
	GetMesh()->SetCollisionEnabled(ECollisionEnabled::NoCollision);

	Arm = CreateDefaultSubobject<UDVKSpringArm>(TEXT("Arm"));
	Arm->SetupAttachment(GetCapsuleComponent());
	Arm->SetRelativeLocation(FVector(0, 0, 62.f));
	Arm->TargetArmLength = 300.f;
	Arm->SocketOffset = FVector(0.f, 42.f, 8.f); // lệch vai nhẹ để nhân vật không che giữa khung
	Arm->ProbeSize = 14.f;
	Arm->bDoCollisionTest = true;
	Arm->bUsePawnControlRotation = true;
	Arm->bEnableCameraLag = true;
	Arm->CameraLagSpeed = 14.f;
	Arm->CameraLagMaxDistance = 40.f;
	Camera = CreateDefaultSubobject<UCameraComponent>(TEXT("Camera"));
	Camera->SetupAttachment(Arm, USpringArmComponent::SocketName);
	Camera->SetFieldOfView(75.f);
	Camera->bUsePawnControlRotation = false;

	auto MakeSM = [this](const TCHAR* Name) {
		UStaticMeshComponent* C = CreateDefaultSubobject<UStaticMeshComponent>(Name);
		C->SetupAttachment(GetMesh());
		C->SetCollisionEnabled(ECollisionEnabled::NoCollision);
		C->SetGenerateOverlapEvents(false);
		C->SetSimulatePhysics(false);
		return C; };
	Sword = MakeSM(TEXT("Sword"));
	Hair = MakeSM(TEXT("Hair"));
	HairSk = CreateDefaultSubobject<USkeletalMeshComponent>(TEXT("HairSk"));
	HairSk->SetupAttachment(GetMesh());
	HairSk->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	HairSk->SetGenerateOverlapEvents(false);
	// Thân không có Physics Asset nên bUseBoundsFromLeaderPoseComponent vô hiệu: tóc giữ khung bao lúc đứng và bị loại khỏi hình khi đầu hạ thấp.
	GetMesh()->bComponentUseFixedSkelBounds = true; // tóc lấy khung bao cả người
	HairSk->bIgnoreLeaderPoseComponentLOD = true;   // thân chỉ có một LOD, tóc tự chọn LOD
	HairSk->bSyncAttachParentLOD = false;
	PlaceholderBody = MakeSM(TEXT("PlaceholderBody"));
	PlaceholderNose = MakeSM(TEXT("PlaceholderNose"));

	static ConstructorHelpers::FObjectFinder<UStaticMesh> Cyl(TEXT("/Engine/BasicShapes/Cylinder.Cylinder"));
	static ConstructorHelpers::FObjectFinder<UStaticMesh> Cube(TEXT("/Engine/BasicShapes/Cube.Cube"));
	PlaceholderBody->SetStaticMesh(Cyl.Object);
	PlaceholderNose->SetStaticMesh(Cube.Object);
	// Mesh quay -90: hướng trước của nhân vật là +Y cục bộ của Mesh.
	PlaceholderBody->SetRelativeLocation(FVector(0, 0, 98.f));
	PlaceholderBody->SetRelativeScale3D(FVector(0.5f, 0.5f, 1.96f));
	PlaceholderNose->SetRelativeLocation(FVector(0, 30.f, 165.f));
	PlaceholderNose->SetRelativeScale3D(FVector(0.12f, 0.3f, 0.12f));
}

void ADVKKnight::PostInitializeComponents()
{
	Super::PostInitializeComponents();
	if (GetWorld() && GetWorld()->IsGameWorld()) { LoadVisuals(); }
}

void ADVKKnight::LoadVisuals()
{
	USkeletalMeshComponent* M = GetMesh();
	// Bộ hoàn thiện nằm ở /Game/DVK/V2; thêm -DVKMock vào dòng lệnh để so với mock.
	if (!FParse::Param(FCommandLine::Get(), TEXT("DVKMock")))
	{
		// Mặc định cầm kiếm; thêm -DVKGiao vào dòng lệnh để cầm giáo.
		if (FParse::Param(FCommandLine::Get(), TEXT("DVKGiao"))) { Setup = LoadObject<UDVKKnightSetup>(nullptr, TEXT("/Game/DVK/Giao/DA_GiaoSetup.DA_GiaoSetup"), nullptr, LOAD_NoWarn | LOAD_Quiet); }
		if (!Setup) { Setup = LoadObject<UDVKKnightSetup>(nullptr, TEXT("/Game/DVK/V2/Character/DA_KnightSetup.DA_KnightSetup"), nullptr, LOAD_NoWarn | LOAD_Quiet); }
	}
	if (!Setup || !Setup->SkeletalMesh)
	{
		Setup = LoadObject<UDVKKnightSetup>(nullptr, TEXT("/Game/DVK/Character/DA_KnightSetup.DA_KnightSetup"), nullptr, LOAD_NoWarn | LOAD_Quiet);
	}
	const UDVKKnightSetup* S2 = Setup && Setup->SkeletalMesh ? Setup.Get() : nullptr;
	bSpear = S2 && S2->bSpear;
	if (bSpear) { Arm->TargetArmLength = 430.f; Arm->SocketOffset = FVector(0.f, 30.f, 0.f); } // giáo dài 2,85 m: lùi máy để thấy trọn mũi giáo và chân
	if (!bSpear && WantsMagic())
	{
		Phep = NewObject<UDVKPhep>(this, TEXT("Phep"));
		Arm->SetUsingAbsoluteRotation(true); // người xoay về hướng ngắm sau khi cần máy đã tính: không được kéo góc nhìn theo
		Arm->TargetArmLength = 320.f;
		Arm->SocketOffset = FVector(0.f, 62.f, 14.f); // lệch vai nhiều hơn để người không che tâm ngắm
	}
	if (S2 && S2->WalkSpeed > 0.f) { WalkSpeed = S2->WalkSpeed; }
	if (S2 && S2->RunSpeed > 0.f) { RunSpeed = S2->RunSpeed; }
	UAnimSequence* RunPhep = Phep ? TryLoad<UAnimSequence>(TEXT("/Game/DVK/Phep/AS_P_Run.AS_P_Run")) : nullptr;
	if (RunPhep) { RunSpeed = 570.f; }
	UE_LOG(LogDVK, Display, TEXT("Bo nhan vat: %s, di %.0f chay %.0f cm/s"), S2 ? *S2->GetPathName() : TEXT("mock"), WalkSpeed, RunSpeed);
	if (USkeletalMesh* SK = S2 ? S2->SkeletalMesh.Get() : TryLoad<USkeletalMesh>(P_Mesh))
	{
		bRealMesh = true;
		M->SetSkeletalMeshAsset(SK);
		M->SetAnimationMode(EAnimationMode::AnimationBlueprint);
		M->SetAnimInstanceClass(UDVKAnimInstance::StaticClass());
		if (UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(M->GetAnimInstance()))
		{
			// Không trộn clip mock (74 xương) vào lưới V2.
			AI->Idle = S2 ? S2->Idle.Get() : TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Idle.AS_Idle"));
			AI->Walk = S2 ? S2->Walk.Get() : TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Walk.AS_Walk"));
			AI->Run  = S2 ? S2->Run.Get()  : TryLoad<UAnimSequence>(TEXT("/Game/DVK/Anim/AS_Run.AS_Run"));
			AI->WalkClipSpeed = S2 ? S2->WalkClipSpeed : 0.f;
			AI->RunClipSpeed = S2 ? S2->RunClipSpeed : 0.f;
			AI->bTuck = !bSpear && !Phep;
			if (RunPhep) { AI->Run = RunPhep; AI->RunClipSpeed = 584.2f; } // anims/phep/fbx/AS_P_Run.json
			AI->WalkSpeed = WalkSpeed;
			AI->RunSpeed = RunSpeed;
		}
		PlaceholderBody->SetVisibility(false);
		PlaceholderNose->SetVisibility(false);
		const int32 SwordBone = SK->GetSkeleton() ? SK->GetSkeleton()->GetReferenceSkeleton().FindBoneIndex(TEXT("Sword_R")) : INDEX_NONE;
		if (SwordBone != INDEX_NONE)
		{
			UE_LOG(LogDVK, Display, TEXT("Sword_R Translation Retargeting = %s"), *UEnum::GetValueAsString(SK->GetSkeleton()->GetBoneTranslationRetargetingMode(SwordBone)));
		}
		const FBoxSphereBounds B = SK->GetBounds();
		UE_LOG(LogDVK, Display, TEXT("SK_NuHiepSi: cao %.1f cm, day %.1f, xuong %d"), B.BoxExtent.Z * 2, B.Origin.Z - B.BoxExtent.Z, SK->GetRefSkeleton().GetNum());
	}

	SlashMontage = S2 ? S2->SlashMontage.Get() : TryLoad<UAnimMontage>(P_Slash);
	SlashMoveMontage = S2 ? S2->SlashMoveMontage.Get() : nullptr;
	if (!S2 && !SlashMontage && bRealMesh)
	{
		if (UAnimSequence* Seq = TryLoad<UAnimSequence>(P_SlashSeq))
		{
			SlashMontage = UAnimMontage::CreateSlotAnimationAsDynamicMontage(Seq, TEXT("DefaultSlot"), 0.08f, 0.12f);
		}
	}

	const FName SwordSocket(TEXT("Sword_R"));
	if (UStaticMesh* S = S2 && S2->Sword ? S2->Sword.Get() : TryLoad<UStaticMesh>(P_Sword))
	{
		Sword->SetStaticMesh(S);
	}
	else
	{
		Sword->SetStaticMesh(PlaceholderNose->GetStaticMesh());
		Sword->SetRelativeScale3D(FVector(0.05f, 0.02f, 0.9f));
	}
	if (bRealMesh && M->DoesSocketExist(SwordSocket))
	{
		const FVector Keep = Sword->GetRelativeScale3D();
		Sword->AttachToComponent(M, FAttachmentTransformRules::SnapToTargetNotIncludingScale, SwordSocket);
		// Xương FBX của Blender có thể mang scale 100; kiếm luôn giữ scale thế giới 1.
		Sword->SetWorldScale3D(Keep);
	}
	else
	{
		if (bRealMesh) { UE_LOG(LogDVK, Warning, TEXT("Khong thay socket Sword_R, kiem dat ben hong")); }
		Sword->SetRelativeLocation(FVector(-38.f, 12.f, 95.f));
	}

	if (Phep) { Sword->SetVisibility(false); }
	if (UStaticMesh* H = S2 && S2->Hair ? S2->Hair.Get() : TryLoad<UStaticMesh>(P_Hair))
	{
		Hair->SetStaticMesh(H);
		// SM_HairTemp đã quay sẵn theo trục xương head (socket.json): gắn identity, scale thế giới 1.
		const FName Head(TEXT("head"));
		if (bRealMesh && M->DoesSocketExist(Head))
		{
			Hair->AttachToComponent(M, FAttachmentTransformRules::SnapToTargetNotIncludingScale, Head);
			Hair->SetWorldScale3D(FVector::OneVector);
		}
		else { Hair->SetVisibility(false); }
	}
	else { Hair->SetVisibility(false); }

	if (bRealMesh && Setup && Setup->HairSkel)
	{
		HairSk->SetSkeletalMeshAsset(Setup->HairSkel);
		HairSk->SetLeaderPoseComponent(GetMesh(), true);
		Hair->SetVisibility(false);
		UE_LOG(LogDVK, Display, TEXT("Toc co xuong: %s"), *Setup->HairSkel->GetName());
	}
	if (Setup && bRealMesh)
	{
		for (const FDVKAccessory& A : Setup->Accessories)
		{
			if (!A.Mesh || !M->DoesSocketExist(A.Bone))
			{
				UE_LOG(LogDVK, Warning, TEXT("Bo qua phu kien %s, xuong '%s'"), *GetNameSafe(A.Mesh), *A.Bone.ToString());
				continue;
			}
			UStaticMeshComponent* C = NewObject<UStaticMeshComponent>(this, *FString::Printf(TEXT("Acc_%s"), *A.Mesh->GetName()));
			C->SetStaticMesh(A.Mesh);
			C->SetCollisionEnabled(ECollisionEnabled::NoCollision);
			C->SetGenerateOverlapEvents(false);
			C->SetVisibility(A.bVisible);
			C->SetupAttachment(M, A.Bone);
			C->SetRelativeTransform(A.Relative);
			C->RegisterComponent();
			C->SetWorldScale3D(A.Relative.GetScale3D());
			Accessories.Add(C);
			UE_LOG(LogDVK, Display, TEXT("Phu kien %s -> %s hien=%d"), *A.Mesh->GetName(), *A.Bone.ToString(), A.bVisible ? 1 : 0);
		}
	}
}

void ADVKKnight::BeginPlay()
{
	Super::BeginPlay();
	LoadOptions();
	RefreshSpeed();
	if (bRealMesh && Setup && Setup->SkeletalMesh) { LoadDash(); }
	if (bRealMesh && GetNetMode() != NM_DedicatedServer) { Audio = MakeShared<FDVKAudio>(this); if (Phep) { Phep->RegisterComponent(); } else if (!bSpear) { HeavyFX = FDVKHeavyFX::Make(this, DVKWeaponFX_Kiem()); } }
	if (UAnimInstance* AI = GetMesh()->GetAnimInstance())
	{
		UE_LOG(LogDVK, Display, TEXT("AnimInstance %s, kiem gan vao '%s' scale %s"), *AI->GetClass()->GetName(), *Sword->GetAttachSocketName().ToString(), *Sword->GetComponentScale().ToString());
	}
}

void ADVKKnight::BuildInput()
{
	if (IMC) { return; }
	auto MakeIA = [this](const TCHAR* Name, EInputActionValueType Type) {
		UInputAction* A = NewObject<UInputAction>(this, Name);
		A->ValueType = Type;
		return A; };
	IA_Move  = MakeIA(TEXT("IA_Move"), EInputActionValueType::Axis2D);
	IA_Look  = MakeIA(TEXT("IA_Look"), EInputActionValueType::Axis2D);
	IA_Run   = MakeIA(TEXT("IA_Run"), EInputActionValueType::Boolean);
	IA_Slash = MakeIA(TEXT("IA_Slash"), EInputActionValueType::Boolean);
	IA_Heavy = MakeIA(TEXT("IA_Heavy"), EInputActionValueType::Boolean);
	IA_Jump  = MakeIA(TEXT("IA_Jump"), EInputActionValueType::Boolean);
	IA_Dash  = MakeIA(TEXT("IA_Dash"), EInputActionValueType::Boolean);
	IA_LookPad = MakeIA(TEXT("IA_LookPad"), EInputActionValueType::Axis2D);
	IA_Plant = MakeIA(TEXT("IA_Plant"), EInputActionValueType::Boolean);
	IA_Fire  = MakeIA(TEXT("IA_Fire"), EInputActionValueType::Boolean);
	IA_Slow  = MakeIA(TEXT("IA_Slow"), EInputActionValueType::Boolean);
	IA_Legend = MakeIA(TEXT("IA_Legend"), EInputActionValueType::Boolean);
	IA_Weather = MakeIA(TEXT("IA_Weather"), EInputActionValueType::Boolean);
	IA_Slow->bTriggerWhenPaused = IA_Legend->bTriggerWhenPaused = true;
	IA_Quit  = MakeIA(TEXT("IA_Quit"), EInputActionValueType::Boolean);

	IMC = NewObject<UInputMappingContext>(this, TEXT("IMC_DVK"));
	auto Neg = [this] { return NewObject<UInputModifierNegate>(IMC); };
	auto Swz = [this] { UInputModifierSwizzleAxis* S = NewObject<UInputModifierSwizzleAxis>(IMC); S->Order = EInputAxisSwizzle::YXZ; return S; };
	IMC->MapKey(IA_Move, EKeys::D);
	IMC->MapKey(IA_Move, EKeys::A).Modifiers.Add(Neg());
	IMC->MapKey(IA_Move, EKeys::W).Modifiers.Add(Swz());
	{ FEnhancedActionKeyMapping& K = IMC->MapKey(IA_Move, EKeys::S); K.Modifiers.Add(Neg()); K.Modifiers.Add(Swz()); }
	IMC->MapKey(IA_Look, EKeys::Mouse2D);
	IMC->MapKey(IA_Run, EKeys::LeftShift);
	IMC->MapKey(IA_Run, EKeys::RightShift);
	IMC->MapKey(IA_Slash, EKeys::LeftMouseButton);
	IMC->MapKey(IA_Heavy, EKeys::RightMouseButton);
	IMC->MapKey(IA_Jump, EKeys::SpaceBar);
	if (!WantsMagic()) { IMC->MapKey(IA_Dash, EKeys::Q); } // mode phép: Q là lốc xoáy
	IMC->MapKey(IA_Dash, EKeys::LeftControl);
	IMC->MapKey(IA_Quit, EKeys::Escape);
	IMC->MapKey(IA_Plant, EKeys::F);
	IMC->MapKey(IA_Slow, EKeys::T);
	IMC->MapKey(IA_Fire, EKeys::CapsLock);
	IMC->MapKey(IA_Legend, EKeys::H);
	IMC->MapKey(IA_Weather, EKeys::R);
	// Tay cầm kiểu Xbox
	auto Dead = [this] { UInputModifierDeadZone* Z = NewObject<UInputModifierDeadZone>(IMC); Z->LowerThreshold = 0.2f; Z->UpperThreshold = 0.95f; Z->Type = EDeadZoneType::Radial; return Z; };
	IMC->MapKey(IA_Move, EKeys::Gamepad_Left2D).Modifiers.Add(Dead());
	IMC->MapKey(IA_LookPad, EKeys::Gamepad_Right2D).Modifiers.Add(Dead());
	IMC->MapKey(IA_Run, EKeys::Gamepad_RightTrigger);
	IMC->MapKey(IA_Run, EKeys::Gamepad_LeftShoulder);
	IMC->MapKey(IA_Slash, EKeys::Gamepad_FaceButton_Left);
	IMC->MapKey(IA_Heavy, EKeys::Gamepad_FaceButton_Top);
	IMC->MapKey(IA_Jump, EKeys::Gamepad_FaceButton_Bottom);
	IMC->MapKey(IA_Dash, EKeys::Gamepad_FaceButton_Right);
	IMC->MapKey(IA_Plant, EKeys::Gamepad_DPad_Down);
	IMC->MapKey(IA_Slow, EKeys::Gamepad_Special_Left);
	IMC->MapKey(IA_Legend, EKeys::Gamepad_Special_Right);
	IMC->MapKey(IA_Weather, EKeys::Gamepad_DPad_Left);
}

void ADVKKnight::PawnClientRestart()
{
	Super::PawnClientRestart();
	BuildInput();
	if (APlayerController* PC = Cast<APlayerController>(GetController()))
	{
		if (UEnhancedInputLocalPlayerSubsystem* Sub = ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PC->GetLocalPlayer()))
		{
			FModifyContextOptions Opt;
			Opt.bIgnoreAllPressedKeysUntilRelease = MagicMode < 0; // vừa đổi chế độ thì phím đang giữ vẫn ăn
			if (!Sub->HasMappingContext(IMC)) { Sub->AddMappingContext(IMC, 0, Opt); }
		}
		if (!FParse::Param(FCommandLine::Get(), TEXT("DVKTest")))
		{
			PC->SetInputMode(FInputModeGameOnly());
			PC->SetShowMouseCursor(false);
		}
		PC->PlayerCameraManager->ViewPitchMin = -70.f;
		PC->PlayerCameraManager->ViewPitchMax = 35.f;
	}
}

void ADVKKnight::SetupPlayerInputComponent(UInputComponent* PIC)
{
	Super::SetupPlayerInputComponent(PIC);
	BuildInput();
	if (UEnhancedInputComponent* E = Cast<UEnhancedInputComponent>(PIC))
	{
		E->BindAction(IA_Move, ETriggerEvent::Triggered, this, &ADVKKnight::OnMove);
		E->BindAction(IA_Look, ETriggerEvent::Triggered, this, &ADVKKnight::OnLook);
		E->BindAction(IA_Run, ETriggerEvent::Started, this, &ADVKKnight::OnRunStart);
		E->BindAction(IA_Run, ETriggerEvent::Completed, this, &ADVKKnight::OnRunStop);
		E->BindAction(IA_Run, ETriggerEvent::Canceled, this, &ADVKKnight::OnRunStop);
		E->BindAction(IA_Slash, ETriggerEvent::Started, this, &ADVKKnight::OnSlash);
		E->BindAction(IA_Heavy, ETriggerEvent::Started, this, &ADVKKnight::OnHeavy);
		E->BindAction(IA_Slash, ETriggerEvent::Completed, this, &ADVKKnight::OnSlashOff);
		E->BindAction(IA_Heavy, ETriggerEvent::Completed, this, &ADVKKnight::OnHeavyOff);
		E->BindAction(IA_LookPad, ETriggerEvent::Triggered, this, &ADVKKnight::OnLookPad);
		E->BindAction(IA_Plant, ETriggerEvent::Started, this, &ADVKKnight::OnPlant);
		E->BindAction(IA_Fire, ETriggerEvent::Started, this, &ADVKKnight::OnFire);
		E->BindAction(IA_Slow, ETriggerEvent::Started, this, &ADVKKnight::OnSlow);
		E->BindAction(IA_Legend, ETriggerEvent::Started, this, &ADVKKnight::OnLegend);
		E->BindAction(IA_Weather, ETriggerEvent::Started, this, &ADVKKnight::OnWeather);
		E->BindAction(IA_Dash, ETriggerEvent::Started, this, &ADVKKnight::OnDash);
		E->BindAction(IA_Jump, ETriggerEvent::Started, this, &ADVKKnight::OnJump);
		E->BindAction(IA_Move, ETriggerEvent::Completed, this, &ADVKKnight::OnMoveStop);
		E->BindAction(IA_Quit, ETriggerEvent::Started, this, &ADVKKnight::OnQuit);
		for (const FKey& K : { EKeys::Hyphen, EKeys::Subtract })
		{
			PIC->BindKey(K, IE_Pressed, this, &ADVKKnight::OnMouseSlower);
			PIC->BindKey(K, IE_Repeat, this, &ADVKKnight::OnMouseSlower);
		}
		for (const FKey& K : { EKeys::Equals, EKeys::Add })
		{
			PIC->BindKey(K, IE_Pressed, this, &ADVKKnight::OnMouseFaster);
			PIC->BindKey(K, IE_Repeat, this, &ADVKKnight::OnMouseFaster);
		}
		PIC->BindKey(EKeys::Gamepad_DPad_Up, IE_Pressed, this, &ADVKKnight::OnInvertPadY);
		PIC->BindKey(EKeys::Gamepad_DPad_Right, IE_Pressed, this, &ADVKKnight::OnInvertPadX);
		if (!bSpear) { PIC->BindKey(EKeys::P, IE_Pressed, this, &ADVKKnight::OnSwapMode); }
		if (WantsMagic())
		{
			for (const FKey& K : { EKeys::Q, EKeys::Gamepad_RightShoulder }) { PIC->BindKey(K, IE_Pressed, this, &ADVKKnight::OnLoc); }
			for (const FKey& K : { EKeys::E, EKeys::Gamepad_LeftTrigger }) { PIC->BindKey(K, IE_Pressed, this, &ADVKKnight::OnSetLon); }
		}
		BindTestKeys(PIC);
	}
	else
	{
		UE_LOG(LogDVK, Error, TEXT("InputComponent khong phai EnhancedInputComponent, khong dieu khien duoc"));
	}
}

void ADVKKnight::BindTestKeys(UInputComponent* PIC)
{
#if !UE_BUILD_SHIPPING
	const FKey Keys[] = { EKeys::One, EKeys::Two, EKeys::Three, EKeys::Four, EKeys::Five, EKeys::Six, EKeys::Seven, EKeys::Eight, EKeys::Nine, EKeys::Zero };
	auto Bind = [this, PIC](const FKey& K, TFunction<void()> F)
	{
		FInputKeyBinding B(FInputChord(K), IE_Pressed);
		B.bConsumeInput = false;
		B.KeyDelegate.GetDelegateForManualSet().BindWeakLambda(this, [F] { F(); });
		PIC->KeyBindings.Add(B);
	};
	TestClips.Reset();
	for (int32 I = 0; I < UE_ARRAY_COUNT(TestNames); ++I)
	{
		TestClips.Add(LoadObject<UAnimSequence>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Anim/%s.%s"), TestNames[I], TestNames[I]), nullptr, LOAD_NoWarn | LOAD_Quiet));
		Bind(Keys[I], [this, I] { PlayTestClip(I); });
	}
	Bind(EKeys::V, [this] { SetBoost(Boost < 2.f ? 3.f : Boost < 4.f ? 6.f : 1.f); }); // 1, 3, 6 lần
	float B0 = 1.f;
	if (FParse::Value(FCommandLine::Get(), TEXT("DVKChayNhanh="), B0)) { SetBoost(FMath::Clamp(B0, 1.f, 10.f)); }
#endif
	ShowTestHelp();
}

void ADVKKnight::OnFire() { if (HeavyFX) { HeavyFX->ToggleFire(); } }

void ADVKKnight::OnSlow()
{
	const float S[] = { 1.f, 0.5f, 0.2f };
	SlowStep = (SlowStep + 1) % 3;
	UGameplayStatics::SetGlobalTimeDilation(this, S[SlowStep]);
}

void ADVKKnight::OnWeather() { if (UDVKWeather* W = GetWorld()->GetSubsystem<UDVKWeather>()) { W->Next(); } }

void ADVKKnight::OnLegend() { bHelp = !bHelp; ShowTestHelp(); }

bool ADVKKnight::WantsMagic() const { return MagicMode < 0 ? FParse::Param(FCommandLine::Get(), TEXT("DVKPhep")) : MagicMode == 1; }

// Đang ở trong lượt xử lý phím của chính nhân vật này, nên để khung sau mới thay.
void ADVKKnight::OnSwapMode() { if (!bSpear) { GetWorldTimerManager().SetTimerForNextTick(FTimerDelegate::CreateUObject(this, &ADVKKnight::SwapMode)); } }

void ADVKKnight::SwapMode()
{
	APlayerController* PC = Cast<APlayerController>(Controller);
	if (!PC || IsActorBeingDestroyed()) { return; }
	const FTransform At = GetActorTransform();
	ADVKKnight* N = GetWorld()->SpawnActorDeferred<ADVKKnight>(GetClass(), At, nullptr, nullptr, ESpawnActorCollisionHandlingMethod::AlwaysSpawn);
	if (!N) { return; }
	N->MagicMode = WantsMagic() ? 0 : 1;
	N->bHelp = bHelp;
	N->SlowStep = SlowStep;
	const FRotator View = PC->GetControlRotation();
	const FVector Vel = GetVelocity();
	const bool bAir = GetCharacterMovement()->IsFalling();
	const float OldBoost = Boost, Mouse = MouseScale;
	const bool PadY = bInvertPadY, PadX = bInvertPadX;
	if (UEnhancedInputLocalPlayerSubsystem* Sub = ULocalPlayer::GetSubsystem<UEnhancedInputLocalPlayerSubsystem>(PC->GetLocalPlayer())) { Sub->RemoveMappingContext(IMC); }
	SetActorEnableCollision(false);
	SetActorHiddenInGame(true);
	PC->UnPossess();
	N->FinishSpawning(At);
	PC->Possess(N);
	PC->SetControlRotation(View); // Possess xoay góc nhìn về hướng người
	N->MouseScale = Mouse; N->bInvertPadY = PadY; N->bInvertPadX = PadX;
	if (N->Boost != OldBoost) { N->SetBoost(OldBoost); }
	N->GetCharacterMovement()->Velocity = Vel;
	if (bAir) { N->GetCharacterMovement()->SetMovementMode(MOVE_Falling); }
	UE_LOG(LogDVK, Display, TEXT("Doi che do: %s"), N->HasMagic() ? TEXT("phep") : TEXT("kiem"));
	Destroy();
}

void ADVKKnight::LoadOptions()
{
	if (!GConfig || FParse::Param(FCommandLine::Get(), TEXT("DVKTest"))) { return; } // máy thử luôn dùng mặc định
	GConfig->GetFloat(TEXT("DVK"), TEXT("MouseScale"), MouseScale, GGameUserSettingsIni);
	GConfig->GetBool(TEXT("DVK"), TEXT("InvertPadY"), bInvertPadY, GGameUserSettingsIni);
	GConfig->GetBool(TEXT("DVK"), TEXT("InvertPadX"), bInvertPadX, GGameUserSettingsIni);
	MouseScale = FMath::IsFinite(MouseScale) ? FMath::Clamp(MouseScale, 0.1f, 4.f) : 1.f;
	UE_LOG(LogDVK, Display, TEXT("Tuy chinh: chuot %.0f%%, dao doc %d, dao ngang %d"), MouseScale * 100.f, bInvertPadY, bInvertPadX);
}

void ADVKKnight::SaveOptions() const
{
	UE_LOG(LogDVK, Display, TEXT("Tuy chinh doi: chuot %.0f%%, dao doc %d, dao ngang %d"), MouseScale * 100.f, bInvertPadY, bInvertPadX);
	if (!GConfig || FParse::Param(FCommandLine::Get(), TEXT("DVKTest"))) { return; }
	GConfig->SetFloat(TEXT("DVK"), TEXT("MouseScale"), MouseScale, GGameUserSettingsIni);
	GConfig->SetBool(TEXT("DVK"), TEXT("InvertPadY"), bInvertPadY, GGameUserSettingsIni);
	GConfig->SetBool(TEXT("DVK"), TEXT("InvertPadX"), bInvertPadX, GGameUserSettingsIni);
	GConfig->Flush(false, GGameUserSettingsIni);
}

bool ADVKKnight::OptionsVisible()
{
	if (bHelp) { return true; }
	OnLegend();
	return false;
}

void ADVKKnight::OnMouseSlower() { if (OptionsVisible()) { MouseScale = FMath::Clamp(FMath::RoundToFloat(MouseScale * 10.f - 1.f) / 10.f, 0.1f, 4.f); SaveOptions(); } }
void ADVKKnight::OnMouseFaster() { if (OptionsVisible()) { MouseScale = FMath::Clamp(FMath::RoundToFloat(MouseScale * 10.f + 1.f) / 10.f, 0.1f, 4.f); SaveOptions(); } }
void ADVKKnight::OnInvertPadY() { if (OptionsVisible()) { bInvertPadY = !bInvertPadY; SaveOptions(); } }
void ADVKKnight::OnInvertPadX() { if (OptionsVisible()) { bInvertPadX = !bInvertPadX; SaveOptions(); } }

void ADVKKnight::EndPlay(const EEndPlayReason::Type Reason)
{
	Audio.Reset();
	HeavyFX.Reset();
	bHelp = false;
	ShowTestHelp();
	Super::EndPlay(Reason);
}

void ADVKKnight::OnLookPad(const FInputActionValue& V)
{
	APlayerController* PC = Cast<APlayerController>(Controller);
	if (!PC || !PC->PlayerCameraManager) { return; }
	// Theo giờ thật: quay chậm không làm camera chậm theo. Bình phương để chỉnh nhẹ cho mịn.
	const FVector2D In = V.Get<FVector2D>();
	const FVector2D Sign(bInvertPadX ? -1. : 1., bInvertPadY ? -1. : 1.);
	const FVector2D D = In * Sign * In.Size() * PadLookRate * FMath::Min(FApp::GetDeltaTime(), 0.05);
	FRotator R = PC->GetControlRotation();
	R.Yaw += D.X;
	R.Pitch = FMath::Clamp(FRotator::NormalizeAxis(R.Pitch) + D.Y, (double)PC->PlayerCameraManager->ViewPitchMin, (double)PC->PlayerCameraManager->ViewPitchMax);
	PC->SetControlRotation(R);
}

void ADVKKnight::OnPlant()
{
	UAnimInstance* AI = GetMesh()->GetAnimInstance();
	auto Clip = [](const TCHAR* N) { return LoadObject<UAnimSequence>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Anim/%s.%s"), N, N), nullptr, LOAD_NoWarn | LOAD_Quiet); };
	const bool bRest = bSpear && Setup && Setup->SpearRest.Num() == 3;
	if (!AI || Phep || (bSpear && !bRest)) { return; }
	if (PlantState == 2)
	{
		if (UAnimSequence* S = bRest ? Setup->SpearRest[2].Get() : Clip(TEXT("AS_PlantToIdle")))
		{
			PlantState = 3;
			ActiveSlash = AI->PlaySlotAnimationAsDynamicMontage(S, TEXT("DefaultSlot"), 0.15f, 0.12f);
			FOnMontageEnded End; End.BindUObject(this, &ADVKKnight::OnMontageEnded);
			AI->Montage_SetEndDelegate(End, ActiveSlash);
		}
		return;
	}
	UAnimSequence* Down = bRest ? Setup->SpearRest[0].Get() : Clip(TEXT("AS_IdleToPlant"));
	UAnimSequence* Loop = bRest ? Setup->SpearRest[1].Get() : Clip(TEXT("AS_IdlePlant"));
	if (PlantState != 0 || bSlashing || StopMontage || GetVelocity().Size2D() > 5.f || !Down || !Loop) { return; }
	bSlashing = true;
	PlantState = 1;
	ActiveSlash = AI->PlaySlotAnimationAsDynamicMontage(Down, TEXT("DefaultSlot"), 0.18f, 0.25f, 1.f, 1, 0.f);
	FTimerHandle H;
	// Hết clip chống xuống thì nối sang vòng đứng chống kiếm.
	GetWorldTimerManager().SetTimer(H, FTimerDelegate::CreateWeakLambda(this, [this, Loop]
	{
		UAnimInstance* A = GetMesh()->GetAnimInstance();
		if (PlantState != 1 || !A) { return; }
		PlantState = 2;
		ActiveSlash = A->PlaySlotAnimationAsDynamicMontage(Loop, TEXT("DefaultSlot"), 0.25f, 0.2f, 1.f, 100000);
	}), Down->GetPlayLength() - 0.25f, false);
}

void ADVKKnight::ShowTestHelp()
{
	APlayerController* PC = Cast<APlayerController>(Controller);
	UGameViewportClient* VC = GetWorld() ? GetWorld()->GetGameViewport() : nullptr;
	if (!VC) { return; }
	if (bHelp && !Legend.IsValid() && PC)
	{
		VC->AddViewportWidgetContent(SAssignNew(Legend, SDVKLegend).Player(PC), 10);
	}
	else if (!bHelp && Legend.IsValid())
	{
		VC->RemoveViewportWidgetContent(Legend.ToSharedRef());
		Legend.Reset();
	}
}

void ADVKKnight::PlayTestClip(int32 Index)
{
	UAnimInstance* AI = GetMesh()->GetAnimInstance();
	if (Index == 1) { OnHeavy(); return; }
	if (Index == 2) { OnJump(); return; }
	if (bSlashing || !AI || !TestClips.IsValidIndex(Index) || !TestClips[Index]) { return; }
	UAnimMontage* M = AI->PlaySlotAnimationAsDynamicMontage(TestClips[Index], TEXT("DefaultSlot"), 0.1f, 0.15f);
	if (!M) { UE_LOG(LogDVK, Error, TEXT("Khong phat duoc %s"), TestNames[Index]); return; }
	UE_LOG(LogDVK, Display, TEXT("Thu clip %s, %.3f s"), TestNames[Index], M->GetPlayLength());
	bSlashing = true;
	ActiveSlash = M;
	GetCharacterMovement()->StopMovementImmediately();
	ConsumeMovementInputVector();
	FOnMontageEnded End;
	End.BindUObject(this, &ADVKKnight::OnMontageEnded);
	AI->Montage_SetEndDelegate(End, M);
	GetWorldTimerManager().SetTimer(SlashTimer, this, &ADVKKnight::OnSlashWatchdog, M->GetPlayLength() + 0.75f, false);
}

void ADVKKnight::OnMove(const FInputActionValue& V)
{
	if (!Controller) { return; }
	{
		const FVector2D W = V.Get<FVector2D>();
		const FRotator YawOnly(0.f, Controller->GetControlRotation().Yaw, 0.f);
		WishDir = YawOnly.RotateVector(FVector(W.Y, W.X, 0.f)).GetSafeNormal2D();
		WishTime = GetWorld()->GetTimeSeconds();
	}
	if (bSlashing)
	{
		if (DashIdx >= 0) { LeaveDash(); return; }
		// Trong chuỗi đòn, không bấm tiếp mà đẩy cần: bỏ phần thu kiếm, đi luôn.
		UAnimInstance* CAI = GetMesh()->GetAnimInstance();
		if (ComboIdx >= 0 && !bComboQueued && Drive && CAI && ActiveSlash && CAI->Montage_GetPosition(ActiveSlash) > ChainAt(*Drive) + 0.2f) { CAI->Montage_Stop(0.2f, ActiveSlash); FinishSlash(false); return; }
		if (bSpear && Setup && Drive == &Setup->SlashHeavy && !bComboQueued && CAI && ActiveSlash && CAI->Montage_GetPosition(ActiveSlash) > ChainAt(*Drive) + 0.35f) { CAI->Montage_Stop(0.25f, ActiveSlash); FinishSlash(false); return; }
		// Đã chạm đất sau cú nhảy và còn giữ phím đi: bỏ phần đứng dậy, đi tiếp ngay.
		UAnimInstance* AI = GetMesh()->GetAnimInstance();
		if (PlantState == 2) { OnPlant(); }
		if (Drive && Setup && Drive == &Setup->Jump && AI && ActiveSlash && AI->Montage_GetPosition(ActiveSlash) > Drive->LandTime + 0.1f) { AI->Montage_Stop(0.3f, ActiveSlash); FinishSlash(false); }
		return;
	}
	bWantStop = false;
	if (StopMontage)
	{
		UAnimMontage* S = StopMontage;
		StopMontage = nullptr;
		SetDrive(false);
		if (UAnimInstance* AI = GetMesh()->GetAnimInstance()) { AI->Montage_Stop(0.12f, S); }
	}
	const FVector2D In = V.Get<FVector2D>();
	const FRotationMatrix Yaw(FRotator(0.f, Controller->GetControlRotation().Yaw, 0.f));
	AddMovementInput(Yaw.GetUnitAxis(EAxis::X), In.Y);
	AddMovementInput(Yaw.GetUnitAxis(EAxis::Y), In.X);
}

void ADVKKnight::OnLook(const FInputActionValue& V)
{
	const FVector2D In = V.Get<FVector2D>() * LookSensitivity * MouseScale;
	AddControllerYawInput(In.X);
	AddControllerPitchInput(-In.Y);
}

void ADVKKnight::OnRunStart() { bRunHeld = true; RefreshSpeed(); }
void ADVKKnight::OnRunStop() { bRunHeld = false; RefreshSpeed(); }
void ADVKKnight::OnQuit() { UKismetSystemLibrary::QuitGame(this, Cast<APlayerController>(Controller), EQuitPreference::Quit, false); }
void ADVKKnight::RefreshSpeed() { GetCharacterMovement()->MaxWalkSpeed = bRunHeld ? RunSpeed * Boost : WalkSpeed; }

void ADVKKnight::SetBoost(float B)
{
	Boost = B;
	UCharacterMovementComponent* Move = GetCharacterMovement();
	Move->MaxAcceleration = 1400.f * B;
	Move->BrakingDecelerationWalking = 1400.f * B;
	RefreshSpeed();
	if (GEngine) { GEngine->AddOnScreenDebugMessage(7701, 3.f, FColor::Yellow, FString::Printf(TEXT("Chay x%.0f (phim V)"), B)); }
	UE_LOG(LogDVK, Display, TEXT("Chay x%.0f: %.0f cm/s"), B, RunSpeed * B);
}

void ADVKKnight::SetDrive(bool bOn)
{
	UCharacterMovementComponent* Move = GetCharacterMovement();
	Move->GroundFriction = bOn ? 0.f : 7.f;
	Move->BrakingDecelerationWalking = bOn ? 0.f : 1400.f * Boost;
	if (!bOn)
	{
		Drive = nullptr;
		if (UDVKAnimInstance* DAI = Cast<UDVKAnimInstance>(GetMesh()->GetAnimInstance())) { DAI->bHoldIdle = false; }
	}
}

int32 ADVKKnight::UpperNext() const
{
	// AS_SlashMove kết thúc với kiếm bên phải. Chuỗi AS_Light: đòn 3 bắt đầu từ bên phải; chuỗi AS_Combo cũ: đòn 2.
	const bool bLight = Setup->Combo.Num() > 2 && Setup->Combo[0].Clip && Setup->Combo[0].Clip->GetName().StartsWith(TEXT("AS_Light"));
	return bLight ? 2 : Setup->Combo.Num() > 1 ? 1 : 0;
}

float ADVKKnight::ChainAt(const FDVKMove& Mv) { return Mv.ChainTime >= 0.f ? Mv.ChainTime : FMath::Max(Mv.PeakTime, 0.f) + 0.15f; }

bool ADVKKnight::PlayCombo(int32 Index, float BlendIn)
{
	if (!Setup || !Setup->Combo.IsValidIndex(Index)) { return false; }
	if (GetWorld()->GetTimeSeconds() - WishTime < 0.12 && !WishDir.IsNearlyZero()) { FaceTarget = WishDir.Rotation(); }
	else { FaceTarget = FRotator(0.f, GetActorRotation().Yaw, 0.f); }
	const bool bChained = ComboIdx >= 0;
	bComboQueued = bHeavyQueued = false;
	bUpperChain = false;
	if (!PlayMove(Setup->Combo[Index], 0.f, true, BlendIn)) { return false; }
	DriveDir = FaceTarget.Vector();
	if (bChained) { ++SlashEnds; }
	ComboIdx = Index;
	++SlashStarts;
	SlashStartTime = GetWorld()->GetTimeSeconds();
	return true;
}

bool ADVKKnight::PlayMove(const FDVKMove& Mv, float Start, bool bLock, float BlendIn)
{
	UAnimInstance* AI = GetMesh()->GetAnimInstance();
	if (!AI || !Mv.Clip) { return false; }
	UAnimMontage* M = AI->PlaySlotAnimationAsDynamicMontage(Mv.Clip, TEXT("DefaultSlot"), BlendIn >= 0.f ? BlendIn : Mv.BlendIn, Mv.BlendOut, Mv.PlayRate, 1, -1.f, Start);
	if (!M) { UE_LOG(LogDVK, Error, TEXT("Khong phat duoc %s"), *Mv.Clip->GetName()); return false; }
	UE_LOG(LogDVK, Display, TEXT("Dong tac %s tu %.2f s"), *Mv.Clip->GetName(), Start);
	ConsumeMovementInputVector();
	DriveDir = GetActorForwardVector();
	JumpSpeed = 0.f;
	bWantStop = false;
	StopMontage = nullptr;
	SetDrive(true);
	Drive = &Mv;
	FOnMontageEnded End;
	if (bLock)
	{
		bSlashing = true;
		ActiveSlash = M;
		End.BindUObject(this, &ADVKKnight::OnMontageEnded);
		GetWorldTimerManager().SetTimer(SlashTimer, this, &ADVKKnight::OnSlashWatchdog, (M->GetPlayLength() - Start) / FMath::Max(Mv.PlayRate, 0.1f) + 0.75f, false);
	}
	else
	{
		StopMontage = M;
		End.BindUObject(this, &ADVKKnight::OnStopEnded);
	}
	AI->Montage_SetEndDelegate(End, M);
	return true;
}

void ADVKKnight::OnStopEnded(UAnimMontage* Montage, bool)
{
	if (Montage == StopMontage) { StopMontage = nullptr; SetDrive(false); GetCharacterMovement()->StopMovementImmediately(); }
}

void ADVKKnight::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (Audio) { Audio->Tick(DeltaSeconds); }
	if (DashWant >= 0.0) { TryDash(); }
	if (Kick > 0.f)
	{
		// Đỉnh đòn: khung nhìn chúi vào nhanh rồi về êm trong khoảng 0,3 s.
		Kick = FMath::Max(0.f, Kick - DeltaSeconds / 0.3f);
		Camera->SetFieldOfView(75.f - 5.f * Kick * Kick);
	}
	// Quỳ, nhún sâu: hạ tâm máy theo hông để nhân vật không tụt khỏi mép dưới khung. Đứng, đi, nhảy lên: không đổi.
	const float Hip = bRealMesh ? (float)GetMesh()->GetSocketTransform(TEXT("pelvis"), RTS_Component).GetTranslation().Z : 102.f;
	const float ArmDt = FMath::Clamp(DeltaSeconds, 0.001f, 0.05f);
	const float HipVel = FMath::Clamp((Hip - HipLast) / ArmDt, -400.f, 0.f); // chỉ lấy lúc hông đang rơi
	HipLast = Hip;
	// Chém mạnh, từ lúc rời đất: đón trước cú quỳ 0,4 s. Còn lại chỉ hạ khi hông dưới 85 cm.
	const UAnimInstance* ArmAI = GetMesh()->GetAnimInstance();
	const bool bHeavyFall = Drive && Setup && Drive == &Setup->SlashHeavy && ArmAI && ActiveSlash && ArmAI->Montage_GetPosition(ActiveSlash) > Drive->LeaveTime;
	const float ArmGoal = bHeavyFall ? 0.8f * FMath::Min(0.f, Hip + 0.4f * HipVel - 115.f) : 1.1f * FMath::Min(0.f, Hip - 85.f);
	float ArmZ = (float)Arm->TargetOffset.Z;
	FMath::CriticallyDampedSmoothing(ArmZ, ArmRate, ArmGoal, 0.f, ArmDt, ArmGoal < ArmZ ? 0.18f : 0.35f);
	Arm->TargetOffset.Z = ArmZ;
	const float Sp = GetVelocity().Size2D();
	if (Drive)
	{
		UAnimInstance* AI = GetMesh()->GetAnimInstance();
		UAnimMontage* M = StopMontage ? StopMontage : ActiveSlash;
		const float T = AI && M ? AI->Montage_GetPosition(M) : 0.f;
		if (UDVKAnimInstance* DAI = Cast<UDVKAnimInstance>(AI)) { DAI->bHoldIdle = JumpSpeed <= 0.f && T > 0.2f; } // chờ trộn vào xong mới đổi lớp dưới
		float V = 0.f;
		if (Drive->Speed.Num() > 0)
		{
			const float F = T * 30.f;
			const int32 I = FMath::Clamp(FMath::FloorToInt(F), 0, Drive->Speed.Num() - 1), J = FMath::Min(I + 1, Drive->Speed.Num() - 1);
			V = FMath::Lerp(Drive->Speed[I], Drive->Speed[J], FMath::Clamp(F - I, 0.f, 1.f)) * Drive->PlayRate * (HeavyFX ? HeavyFX->Rate : 1.f);
		}
		else if (JumpSpeed > 0.f && T < Drive->LandTime) { V = JumpSpeed; }
		FVector PathVel = FVector::ZeroVector;
		if (Drive->Path.Num() > 1)
		{
			// Lấy hiệu quãng đường trong đúng khung này, nên tổng quãng đi luôn khớp clip.
			const FVector2D D = (PathAt(*Drive, T + DeltaSeconds * Drive->PlayRate) - PathAt(*Drive, T)) / FMath::Max(DeltaSeconds, 0.001f);
			PathVel = DriveDir * D.X + FVector(-DriveDir.Y, DriveDir.X, 0.f) * D.Y;
		}
		if (DashIdx >= 0 && TickDash(DeltaSeconds, T)) { return; }
		if (ComboIdx >= 0)
		{
			SetActorRotation(FMath::RInterpConstantTo(GetActorRotation(), FaceTarget, DeltaSeconds, 900.f));
			if (bHeavyQueued && T >= ChainAt(*Drive)) { PlayHeavy(ComboIdx == 2 ? Setup->HeavyEntry : 0.5f * Setup->HeavyEntry, ComboIdx == 2 ? 0.05f : 0.15f); return; }
			if (bComboQueued && T >= ChainAt(*Drive))
			{
				const int32 Next = (ComboIdx + 1) % Setup->Combo.Num();
				PlayCombo(Next, Drive->ChainBlend);
				return;
			}
		}
		if (bSpear && Drive == &Setup->SlashHeavy && bComboQueued && T >= ChainAt(*Drive)) { PlayCombo(0, 0.2f); return; }
		UCharacterMovementComponent* Move = GetCharacterMovement();
		if (Drive->Path.Num() > 1) { Move->Velocity = FVector(PathVel.X, PathVel.Y, Move->Velocity.Z); return; }
		Move->Velocity = FVector(DriveDir.X * V, DriveDir.Y * V, Move->Velocity.Z);
		return;
	}
	if (bUpperChain && Setup)
	{
		// Đòn đầu chém lúc đang đi; bấm tiếp thì đứng lại đánh từ đòn thứ hai.
		UDVKAnimInstance* DAI = Cast<UDVKAnimInstance>(GetMesh()->GetAnimInstance());
		if (!DAI || !DAI->Upper) { bUpperChain = false; }
		else if (DAI->UpperTime >= ChainAt(Setup->SlashMove) && PlayCombo(UpperNext(), 0.15f)) { DAI->FadeUpper(0.15f); return; }
	}
	if (bWantStop && !bSlashing && Setup && Setup->StopWalk.Clip && Sp <= WalkSpeed + 5.f)
	{
		bWantStop = false;
		if (Sp > 0.5f * WalkSpeed) { PlayMove(Setup->StopWalk, 0.f, false); }
	}
	MovedTime = Sp > 0.8f * WalkSpeed ? MovedTime + DeltaSeconds : 0.f;
}

void ADVKKnight::OnMoveStop()
{
	const UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(GetMesh()->GetAnimInstance());
	bWantStop = !bSlashing && MovedTime > 0.35f && AI && !AI->Upper;
}

void ADVKKnight::OnSlashOff() { if (Phep) { Phep->Hold(UDVKPhep::Gio, false); } }
void ADVKKnight::OnHeavyOff() { if (Phep) { Phep->Hold(UDVKPhep::Set, false); } }

void ADVKKnight::OnLoc() { if (Phep) { Phep->Spell(UDVKPhep::Loc); } }
void ADVKKnight::OnSetLon() { if (Phep) { Phep->Spell(UDVKPhep::SetLon); } }

void ADVKKnight::OnHeavy()
{
	if (Phep) { Phep->Hold(UDVKPhep::Set, true); return; }
	const UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(GetMesh()->GetAnimInstance());
	if (bSpear && ComboIdx >= 0) { bHeavyQueued = true; return; }
	if (bSlashing || !Setup || !Setup->SlashHeavy.Clip || !AI || AI->Upper) { return; }
	GetCharacterMovement()->StopMovementImmediately();
	if (bSpear) { if (GetWorld()->GetTimeSeconds() - WishTime < 0.12 && !WishDir.IsNearlyZero()) { SetActorRotation(WishDir.Rotation()); } PlayHeavy(0.f, 0.12f); return; }
	if (PlayMove(Setup->SlashHeavy, 0.f, true)) { ++SlashStarts; SlashStartTime = GetWorld()->GetTimeSeconds(); }
}

FVector2D ADVKKnight::PathAt(const FDVKMove& Mv, float T)
{
	const float F = FMath::Clamp(T * 60.f, 0.f, (float)(Mv.Path.Num() - 1));
	const int32 I = FMath::FloorToInt(F), J = FMath::Min(I + 1, Mv.Path.Num() - 1);
	return FMath::Lerp(Mv.Path[I], Mv.Path[J], F - I);
}

bool ADVKKnight::PlayHeavy(float Start, float BlendIn)
{
	const bool bChained = ComboIdx >= 0;
	if (!PlayMove(Setup->SlashHeavy, Start, true, BlendIn)) { return false; }
	if (bChained) { ++SlashEnds; }
	ComboIdx = -1;
	bComboQueued = bHeavyQueued = false;
	++SlashStarts;
	SlashStartTime = GetWorld()->GetTimeSeconds();
	return true;
}

void ADVKKnight::SpearSound(const TCHAR* Name, float Volume) const
{
	if (USoundBase* S = LoadObject<USoundBase>(nullptr, *FString::Printf(TEXT("/Game/DVK/V2/Audio/%s.%s"), Name, Name), nullptr, LOAD_NoWarn | LOAD_Quiet)) { UGameplayStatics::PlaySoundAtLocation(this, S, GetActorLocation(), Volume, FMath::FRandRange(0.94f, 1.02f)); }
}

void ADVKKnight::OnJump()
{
	const UDVKAnimInstance* AI = Cast<UDVKAnimInstance>(GetMesh()->GetAnimInstance());
	if (bSlashing || !Setup || !Setup->Jump.Clip || !AI || AI->Upper) { return; }
	const FVector Vel = GetVelocity();
	const bool bMoving = Vel.Size2D() > 0.5f * WalkSpeed && !StopMontage;
	// Đang đi, chạy: bỏ phần lấy đà, giữ tốc độ ngang tới lúc chạm đất. Đứng yên: phát trọn clip.
	if (!bMoving) { GetCharacterMovement()->StopMovementImmediately(); }
	if (PlayMove(Setup->Jump, bMoving ? FMath::Max(Setup->Jump.LeaveTime + 0.04f, 0.f) : 0.f, true, bMoving ? 0.10f : -1.f) && bMoving) // vào sát lúc rời đất, trộn ngắn: trộn dáng chạy với dáng nhún làm chân chìm
	{
		JumpSpeed = Vel.Size2D();
		DriveDir = Vel.GetSafeNormal2D();
	}
}

void ADVKKnight::OnSlash()
{
	if (Phep) { Phep->Hold(UDVKPhep::Gio, true); return; }
	++SlashRequests;
	if (DashIdx >= 0) { bDashSlash = true; return; }
	if (bSlashing) { bComboQueued = bComboQueued || ComboIdx >= 0 || (bSpear && Drive == &Setup->SlashHeavy); return; }
	UAnimInstance* AI = GetMesh()->GetAnimInstance();
	if (!SlashMontage || !AI)
	{
		UE_LOG(LogDVK, Warning, TEXT("Chua co montage chem hoac AnimInstance, bo qua don"));
		return;
	}
	UDVKAnimInstance* DAI = Cast<UDVKAnimInstance>(AI);
	if (DAI && DAI->Upper) { bUpperChain = Setup && Setup->Combo.Num() > 0 && DAI->UpperTime > 0.05f; return; }
	if (DAI && Setup && Setup->SlashMove.Clip && !StopMontage && GetVelocity().Size2D() > 0.5f * WalkSpeed)
	{
		// Đang đi hoặc chạy: chỉ thân trên chém, chân đi tiếp.
		++SlashStarts;
		SlashStartTime = GetWorld()->GetTimeSeconds();
		bWantStop = false;
		DAI->PlayUpper(Setup->SlashMove.Clip, Setup->SlashMove.BlendIn, Setup->SlashMove.BlendOut, Setup->SlashMove.PeakTime);
		return;
	}
	if (Setup && Setup->Combo.Num() > 0)
	{
		GetCharacterMovement()->StopMovementImmediately();
		if (PlayCombo(0)) { return; }
	}
	StopMontage = nullptr;
	SetDrive(false);
	bWantStop = false;
	bSlashing = true;
	ActiveSlash = SlashMontage;
	GetCharacterMovement()->StopMovementImmediately();
	ConsumeMovementInputVector();
	const float Len = AI->Montage_Play(ActiveSlash);
	if (Len <= 0.f)
	{
		UE_LOG(LogDVK, Error, TEXT("Montage_Play that bai, tra dieu khien ngay"));
		FinishSlash(true);
		return;
	}
	++SlashStarts;
	SlashStartTime = GetWorld()->GetTimeSeconds();
	FOnMontageEnded End;
	End.BindUObject(this, &ADVKKnight::OnMontageEnded);
	AI->Montage_SetEndDelegate(End, ActiveSlash);
	GetWorldTimerManager().SetTimer(SlashTimer, this, &ADVKKnight::OnSlashWatchdog, Len + 0.75f, false);
}

void ADVKKnight::OnSlashPeak()
{
	++SlashPeaks;
	if (bSpear)
	{
		if (Drive && Drive->Power > 0.9f) { SpearSound(TEXT("SFX_Kiem_ChongDat_01"), 1.3f); SpearSound(TEXT("SFX_ChamDat_01"), 1.2f); }
		else { SpearSound(FMath::RandBool() ? TEXT("SFX_Kiem_VutManh_01") : TEXT("SFX_Kiem_VutManh_02"), 0.8f); SpearSound(TEXT("SFX_Vay_02"), 0.6f); }
	}
	if (Drive && Drive->Power > 0.f)
	{
		Kick = Drive->Power;
		if (APlayerController* PC = Cast<APlayerController>(Controller)) { PC->PlayDynamicForceFeedback(0.7f * Drive->Power, 0.16f, true, true, true, true); }
	}
	LastPeakTime = GetWorld()->GetTimeSeconds() - SlashStartTime;
}

void ADVKKnight::InterruptSlash()
{
	if (UAnimInstance* AI = GetMesh()->GetAnimInstance()) { AI->Montage_Stop(0.05f, ActiveSlash); }
}

void ADVKKnight::OnMontageEnded(UAnimMontage* M, bool bInterrupted) { if (M == ActiveSlash) { FinishSlash(bInterrupted); } }

void ADVKKnight::OnSlashWatchdog()
{
	UE_LOG(LogDVK, Error, TEXT("Montage khong bao ket thuc, tra dieu khien bang dong ho du phong"));
	FinishSlash(true);
}

void ADVKKnight::FinishSlash(bool bInterrupted)
{
	if (!bSlashing) { return; }
	bSlashing = false;
	EndDash();
	PlantState = 0;
	ComboIdx = -1;
	bComboQueued = bHeavyQueued = false;
	++SlashEnds;
	if (Drive) { SetDrive(false); GetCharacterMovement()->StopMovementImmediately(); }
	if (bInterrupted) { ++SlashInterrupts; }
	GetWorldTimerManager().ClearTimer(SlashTimer);
	RefreshSpeed();
}
