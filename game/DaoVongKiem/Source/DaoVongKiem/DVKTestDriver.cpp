#include "DVKTestDriver.h"
#include "LegacyScreenPercentageDriver.h"
#include "Scalability.h"
#include "DVKKnight.h"
#include "DVKKnightSetup.h"
#include "DVKWorldActors.h"
#include "DaoVongKiem.h"
#include "Animation/AnimInstance.h"
#include "Animation/AnimMontage.h"
#include "Camera/CameraComponent.h"
#include "Components/CapsuleComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/Engine.h"
#include "Components/HierarchicalInstancedStaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "Engine/StaticMeshActor.h"
#include "EngineUtils.h"
#include "Engine/GameViewportClient.h"
#include "GameFramework/CharacterMovementComponent.h"
#include "GameFramework/GameUserSettings.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/SpringArmComponent.h"
#include "HAL/FileManager.h"
#include "HAL/IConsoleManager.h"
#include "InputKeyEventArgs.h"
#include "Kismet/GameplayStatics.h"
#include "Misc/App.h"
#include "Misc/CommandLine.h"
#include "Misc/FileHelper.h"
#include "Misc/Parse.h"
#include "Misc/Paths.h"
#include "UnrealClient.h"

namespace
{
	const FVector Route[18] = {
		{-16200,-16800,200},{-14600,-16200,300},{-14800,-13000,400},{-17200,-10600,400},{-16800,-8400,500},{-15200,-6400,600},
		{-13400,-5600,700},{-11000,-7000,800},{-9000,-6800,900},{-8000,-5200,900},{-8000,-3600,900},{-8800,-2000,900},
		{-8600,1000,900},{-7000,2800,1000},{-5400,2800,1000},{-4600,1800,1100},{-4000,0,1200},{-2600,0,1200} };
	const float ArriveRadius = 120.f;
	const float FastScale = 6.f;
}

ADVKTestDriver::ADVKTestDriver()
{
	PrimaryActorTick.TickGroup = TG_PostUpdateWork; // đọc tư thế và vị trí đã tính xong của khung này
	PrimaryActorTick.bCanEverTick = true;
}

void ADVKTestDriver::Out(const FString& L)
{
	UE_LOG(LogDVK, Display, TEXT("DVKTEST %s"), *L);
	Lines.Add(L);
}

float ADVKTestDriver::Feet() const
{
	return Knight->GetActorLocation().Z - Knight->GetCapsuleComponent()->GetScaledCapsuleHalfHeight();
}

bool ADVKTestDriver::IsDown(const FKey& K) const { return PC->IsInputKeyDown(K); }

float ADVKTestDriver::SlashLen() const { return Knight->GetSlashMontage() ? Knight->GetSlashMontage()->GetPlayLength() : 1.f; }

void ADVKTestDriver::Key(const FKey& K, bool bDown)
{
	// Nhớ trạng thái mong muốn: IsInputKeyDown chỉ cập nhật ở khung sau nên nhả rồi bấm trong cùng khung sẽ bị bỏ sót.
	TPair<bool, uint64>& W = Want.FindOrAdd(K);
	const bool bFlushed = bDown && W.Key && !IsDown(K) && GFrameCounter > W.Value + 3; // cửa sổ mất tiêu điểm làm nhả phím
	if (W.Key == bDown && !bFlushed) { return; }
	W = TPair<bool, uint64>(bDown, GFrameCounter);
	PC->InputKey(FInputKeyEventArgs(nullptr, FInputDeviceId::CreateFromInternalId(0), K, bDown ? IE_Pressed : IE_Released, FPlatformTime::Cycles64()));
}

void ADVKTestDriver::Shot(const FString& Name)
{
	const FString Path = OutDir / Name + TEXT(".png");
	IFileManager::Get().Delete(*Path, false, true, true);
	FScreenshotRequest::RequestScreenshot(Path, false, false);
}

void ADVKTestDriver::SetFast(bool bFast)
{
	UGameplayStatics::SetGlobalTimeDilation(this, bFast && FParse::Param(FCommandLine::Get(), TEXT("DVKFast")) ? FastScale : 1.f);
}

void ADVKTestDriver::Add(const FString& Name, TFunction<void()> Enter, TFunction<bool()> Run)
{
	Steps.Add({ Name, MoveTemp(Enter), MoveTemp(Run) });
}

void ADVKTestDriver::AddWait(float S)
{
	Add(TEXT("wait"), [] {}, [this, S] { return StepReal >= S; });
}

void ADVKTestDriver::AddTeleport(int32 Idx)
{
	Add(FString::Printf(TEXT("teleport P%02d"), Idx + 1), [this, Idx]
	{
		SetFast(false);
		Key(EKeys::W, false);
		FHitResult Hit;
		FVector P = Route[Idx];
		FCollisionQueryParams Q; Q.AddIgnoredActor(Knight);
		if (GetWorld()->LineTraceSingleByChannel(Hit, P + FVector(0, 0, 350), P - FVector(0, 0, 2000), ECC_Pawn, Q)) { P.Z = Hit.ImpactPoint.Z; }
		Knight->SetActorLocation(P + FVector(0, 0, Knight->GetCapsuleComponent()->GetScaledCapsuleHalfHeight() + 5.f), false, nullptr, ETeleportType::TeleportPhysics);
	}, [this] { return StepReal > 0.3; });
}

void ADVKTestDriver::AddShot(const FString& Name, FVector LookAt, float Pitch, float Settle)
{
	Add(TEXT("shot ") + Name, [this, LookAt, Pitch]
	{
		SetFast(false);
		Key(EKeys::W, false);
		const FVector D = LookAt - Knight->GetActorLocation();
		PC->SetControlRotation(FRotator(Pitch, D.Rotation().Yaw, 0));
		Knight->SetActorRotation(FRotator(0, D.Rotation().Yaw, 0));
	}, [this, Settle] { return StepReal >= Settle; });
	Add(TEXT("shot2 ") + Name, [this, Name] { Shot(Name); }, [this] { return StepReal >= 0.4; });
}

void ADVKTestDriver::AddGoto(int32 Idx, bool bRun)
{
	Add(FString::Printf(TEXT("goto P%02d"), Idx + 1), [this, bRun]
	{
		SetFast(true);
		Best = 1e9f; BestAt = 0; DetourUntil = 0; Tries = 0;
		bOnRoute = true;
		LastPos = Knight->GetActorLocation();
		Key(EKeys::LeftShift, bRun);
	},
	[this, Idx, bRun]
	{
		const FVector Pos = Knight->GetActorLocation();
		const FVector Target = Route[Idx];
		const float Dist = FVector::Dist2D(Pos, Target);
		if (Dist < Best - 10.f) { Best = Dist; BestAt = StepGame; }
		float Yaw = (Target - Pos).Rotation().Yaw;
		if (StepGame < DetourUntil) { Yaw += (Tries % 2) ? 70.f : -70.f; }
		else if (StepGame - BestAt > 2.0)
		{
			++Tries; ++StuckCount;
			Out(FString::Printf(TEXT("KET gan (%.0f, %.0f, %.0f) khi toi P%02d, lan %d"), Pos.X, Pos.Y, Feet(), Idx + 1, Tries));
			DetourUntil = StepGame + 1.0 + 0.4 * Tries;
			Best = 1e9f; BestAt = DetourUntil;
		}
		PC->SetControlRotation(FRotator(-8.f, Yaw, 0));
		Key(EKeys::W, true);
		if (Tries > 5)
		{
			++Teleports;
			Out(FString::Printf(TEXT("THAT BAI: khong toi duoc P%02d, dich chuyen"), Idx + 1));
			Knight->SetActorLocation(Target + FVector(0, 0, 130), false, nullptr, ETeleportType::TeleportPhysics);
			Tries = 0;
			return false;
		}
		if (Dist < ArriveRadius)
		{
			Out(FString::Printf(TEXT("%s P%02d t=%.1fs quang=%.1fm chan_z=%.0f csv_z=%.0f lech=%.0f"), bRun ? TEXT("CHAY") : TEXT("DI"), Idx + 1,
				RouteGameTime, RouteDist / 100, Feet(), Target.Z, Feet() - Target.Z));
			RouteCsv.Add(FString::Printf(TEXT("%s,P%02d,%.0f,%.0f,%.0f,%.0f,%.1f,%.1f"), bRun ? TEXT("run_back") : TEXT("walk_out"), Idx + 1, Pos.X, Pos.Y, Feet(), Target.Z, RouteDist / 100, RouteGameTime));
			bOnRoute = false;
			return true;
		}
		return false;
	});
}

void ADVKTestDriver::AddSlashTests()
{
	auto One = [this](const TCHAR* Kind, int32 i, bool bMove)
	{
		const FString K = Kind;
		Add(FString::Printf(TEXT("slash %s %d"), Kind, i), [this, i, bMove]
		{
			SetFast(false);
			S0 = Knight->SlashRequests; M0 = Knight->SlashStarts; E0 = Knight->SlashEnds;
			bClicked = false; SwordRange = 0;
			if (bMove)
			{
				PC->SetControlRotation(FRotator(-10.f, 60.f * i, 0));
				Key(EKeys::W, true);
			}
			else { Key(EKeys::W, false); }
		},
		[this, K, i, bMove]
		{
			const double Pre = bMove ? 0.8 : 0.25;
			if (!bClicked)
			{
				if (StepReal < Pre) { return false; }
				bClicked = true; ClickAt = StepReal;
				Slot0 = Knight->GetActorTransform().InverseTransformPosition(Knight->GetSword()->GetComponentLocation());
				const float V = Knight->GetVelocity().Size2D();
				Key(EKeys::LeftMouseButton, true);
				SlashCsv.Add(FString::Printf(TEXT("%s,%d,%.0f"), *K, i, V));
				return false;
			}
			if (StepReal - ClickAt > 0.08) { Key(EKeys::LeftMouseButton, false); }
			const FVector Now = Knight->GetActorTransform().InverseTransformPosition(Knight->GetSword()->GetComponentLocation());
			SwordRange = FMath::Max(SwordRange, (float)FVector::Dist(Now, Slot0));
			// tầm với của mũi kiếm tính từ trục nhân vật (kiểm vòng trống 6 m)
			if (const UStaticMesh* SM = Knight->GetSword()->GetStaticMesh())
			{
				const FVector Tip = Knight->GetSword()->GetComponentTransform().TransformPosition(FVector(0, 0, SM->GetBoundingBox().Max.Z));
				TipReach = FMath::Max(TipReach, (float)FVector::Dist2D(Tip, Knight->GetActorLocation()));
				TipLow = FMath::Min(TipLow, (float)(Tip.Z - Feet()));
			}
			// đợi hết đòn theo đúng độ dài montage, thêm 0,4 s
			if (StepReal - ClickAt < SlashLen() + 0.4) { return false; }
			SlashCsv.Last() += FString::Printf(TEXT(",%d,%d,%d,%d,%.0f"), Knight->SlashRequests - S0, Knight->SlashStarts - M0, Knight->SlashEnds - E0, Knight->IsSlashing() ? 1 : 0, SwordRange);
			return true;
		});
	};
	Add(TEXT("slash header"), [this] { SlashCsv.Add(TEXT("kind,index,speed_before,requests,slash_starts,ends,flag_stuck,sword_range_cm")); }, [] { return true; });
	for (int32 i = 1; i <= 10; ++i) { One(TEXT("dung"), i, false); }
	for (int32 i = 1; i <= 10; ++i) { One(TEXT("di"), i, true); }

	Add(TEXT("hold 3s"), [this]
	{
		Key(EKeys::W, false);
		M0 = Knight->SlashStarts; E0 = Knight->SlashEnds;
	},
	[this]
	{
		if (StepReal > 0.3 && StepReal < 3.3) { Key(EKeys::LeftMouseButton, true); }
		else { Key(EKeys::LeftMouseButton, false); }
		if (StepReal < 3.5 + SlashLen()) { return false; }
		Out(FString::Printf(TEXT("NOTIFY luoi nhanh nhat: %d lan / %d don, lan cuoi luc %.3f s"), Knight->SlashPeaks, Knight->SlashStarts, Knight->LastPeakTime));
		Out(FString::Printf(TEXT("GIU CHUOT 3s: so lan phat=%d ket thuc=%d (can 1/1)"), Knight->SlashStarts - M0, Knight->SlashEnds - E0));
		return true;
	});

	Add(TEXT("spam"), [this] { M0 = Knight->SlashStarts; S0 = Knight->SlashRequests; ClickAt = 0; },
	[this]
	{
		// bấm dồn mỗi 0,1 s trong lúc một đòn đang phát
		if (StepReal < 0.5 * SlashLen()) { Key(EKeys::LeftMouseButton, FMath::Fmod(StepReal, 0.1) < 0.05); }
		else { Key(EKeys::LeftMouseButton, false); }
		if (StepReal < 0.55 + SlashLen()) { return false; }
		Out(FString::Printf(TEXT("BAM DON trong mot don: lenh=%d phat=%d (chuoi 5 don: lenh bam trong don duoc giu cho don ke)"), Knight->SlashRequests - S0, Knight->SlashStarts - M0));
		return true;
	});

	Add(TEXT("interrupt"), [this] { E0 = Knight->SlashInterrupts; M0 = MontageStarts; Slot0 = Knight->GetActorLocation(); Key(EKeys::LeftMouseButton, true); },
	[this]
	{
		if (StepReal > 0.05) { Key(EKeys::LeftMouseButton, false); }
		if (StepReal > 0.25 && Knight->IsSlashing()) { Knight->InterruptSlash(); }
		if (StepReal > 0.6) { Key(EKeys::W, true); }
		if (StepReal < 1.6) { return false; }
		Key(EKeys::W, false);
		Out(FString::Printf(TEXT("NGAT GIUA CHUNG: phat=%d ngat=%d co_bSlashing=%d di_tiep=%.0f cm"), MontageStarts - M0, Knight->SlashInterrupts - E0, Knight->IsSlashing() ? 1 : 0,
			FVector::Dist2D(Knight->GetActorLocation(), Slot0)));
		return true;
	});

	Add(TEXT("missing montage"), [this]
	{
		UAnimMontage* Saved = Knight->GetSlashMontage();
		Knight->SetSlashMontage(nullptr);
		Key(EKeys::LeftMouseButton, true);
		ClickAt = 0; bClicked = false;
		Slot0 = Knight->GetActorLocation();
		Steps[StepIdx].Run = [this, Saved]
		{
			if (StepReal > 0.15) { Key(EKeys::LeftMouseButton, false); Key(EKeys::W, true); }
			if (StepReal < 1.0) { return false; }
			Key(EKeys::W, false);
			Out(FString::Printf(TEXT("THIEU MONTAGE: co_bSlashing=%d di_tiep=%.0f cm"), Knight->IsSlashing() ? 1 : 0, FVector::Dist2D(Knight->GetActorLocation(), Slot0)));
			Knight->SetSlashMontage(Saved);
			return true;
		};
	}, [] { return true; });
}

void ADVKTestDriver::AddWallTests()
{
	// Từ P01 chạy thẳng ra biển theo nhiều hướng: tường vô hình phải chặn trên mặt nước, không lọt, không rơi.
	for (const float Yaw : { 180.f, 202.f, 225.f, 247.f, 270.f })
	{
		AddTeleport(0);
		Add(TEXT("wall"), [this, Yaw] { SetFast(true); PC->SetControlRotation(FRotator(-10, Yaw, 0)); Slot0 = Knight->GetActorLocation(); Key(EKeys::LeftShift, true); Key(EKeys::W, true); },
		[this, Yaw]
		{
			if (StepGame < 20.0) { return false; }
			const float V = Knight->GetVelocity().Size2D();
			Key(EKeys::W, false); Key(EKeys::LeftShift, false); SetFast(false);
			const FVector P = Knight->GetActorLocation();
			Out(FString::Printf(TEXT("TUONG BIEN huong %.0f: di duoc %.1f m sau 20 s chay (khong chan: 84 m), dung tai %.0f,%.0f, chan z=%.0f (bien z=0), toc do luc cuoi %.0f"), Yaw, FVector::Dist2D(P, Slot0) / 100, P.X, P.Y, Feet(), V));
			return true;
		});
	}
}

void ADVKTestDriver::GroundCheck()
{
	TArray<UPrimitiveComponent*> Terrain;
	for (TActorIterator<AStaticMeshActor> It(GetWorld()); It; ++It)
	{
		const UStaticMesh* M = It->GetStaticMeshComponent()->GetStaticMesh();
		if (M && M->GetName().Contains(TEXT("Terrain"))) { Terrain.Add(It->GetStaticMeshComponent()); }
	}
	for (TActorIterator<ADVKInstances> It(GetWorld()); It; ++It)
	{
		const UHierarchicalInstancedStaticMeshComponent* C = It->Instances;
		if (!C->GetStaticMesh()) { continue; }
		int32 Miss = 0, High = 0; float Hi = -1e9f, Lo = 1e9f; double Sum = 0; FVector Worst = FVector::ZeroVector;
		for (int32 i = 0; i < C->GetInstanceCount(); ++i)
		{
			FTransform T; C->GetInstanceTransform(i, T, true);
			const FVector P = T.GetLocation();
			bool bHit = false; FHitResult H;
			for (UPrimitiveComponent* Tc : Terrain)
			{
				if (Tc->LineTraceComponent(H, P + FVector(0, 0, 3000), P - FVector(0, 0, 3000), FCollisionQueryParams(NAME_None, true))) { bHit = true; break; }
			}
			if (!bHit) { ++Miss; continue; }
			const float D = P.Z - H.ImpactPoint.Z; Sum += D;
			if (D > Hi) { Hi = D; Worst = P; }
			Lo = FMath::Min(Lo, D); if (D > 10.f) { ++High; }
		}
		const int32 N = C->GetInstanceCount();
		Out(FString::Printf(TEXT("DAT %s: n=%d truot=%d chan-dat tb=%.1f min=%.1f max=%.1f cm (>10cm: %d, cao nhat tai %.0f,%.0f)"), *C->GetStaticMesh()->GetName(), N, Miss, N > Miss ? Sum / (N - Miss) : 0.0, Lo, Hi, High, Worst.X, Worst.Y));
	}
}

void ADVKTestDriver::AddPortraits()
{
	// Quay nhân vật về phía nắng, máy đặt theo yaw tương đối: sau, trước, cận vai.
	struct FView { const TCHAR* Name; float Yaw, Pitch, Len, Z, Fov; };
	static const FView Views[] = { { TEXT("char_back"), 0.f, -4.f, 480.f, 10.f, 45.f }, { TEXT("char_front"), 160.f, -4.f, 480.f, 10.f, 45.f }, { TEXT("char_shoulder"), 145.f, -4.f, 170.f, 70.f, 40.f }, { TEXT("char_side"), 90.f, -4.f, 480.f, 10.f, 45.f } };
	Add(TEXT("portrait pose"), [this] { SetFast(false); Key(EKeys::W, false); Knight->SetActorRotation(FRotator(0, 60.f, 0)); }, [] { return true; });
	for (const FView& V : Views)
	{
		Add(FString(TEXT("view ")) + V.Name, [this, V]
		{
			USpringArmComponent* Arm = Knight->GetArm();
			Arm->TargetArmLength = V.Len; Arm->SocketOffset = FVector::ZeroVector; Arm->SetRelativeLocation(FVector(0, 0, V.Z));
			if (UCameraComponent* C = Knight->FindComponentByClass<UCameraComponent>()) { C->SetFieldOfView(V.Fov); }
			PC->SetControlRotation(FRotator(V.Pitch, Knight->GetActorRotation().Yaw + V.Yaw, 0));
		}, [this] { return StepReal > 1.6; });
		Add(FString(TEXT("snap ")) + V.Name, [this, V] { Shot(V.Name); }, [this] { return StepReal > 0.4; });
	}
	Add(TEXT("view reset"), [this]
	{
		Knight->GetArm()->TargetArmLength = 480.f; Knight->GetArm()->SetRelativeLocation(FVector(0, 0, 10.f));
		PC->SetControlRotation(FRotator(-5.f, Knight->GetActorRotation().Yaw + 125.f, 0));
		const FTransform T = Knight->GetMesh()->GetSocketTransform(TEXT("Sword_R"), RTS_Component);
		// Idle chống kiếm: theo dõi mũi kiếm so với sàn và đuôi kiếm so với bàn tay trong một vòng clip
		IdleTip0 = IdleTip1 = FVector::ZeroVector; TipZMin = 1e9f; TipZMax = -1e9f; HandMin = 1e9f; HandMax = -1e9f; bIdleInit = false;
		Out(FString::Printf(TEXT("Sword_R o Idle (component space): vi tri %s, mui +Z %s"), *T.GetLocation().ToCompactString(), *T.GetUnitAxis(EAxis::Z).ToCompactString()));
	}, [this]
	{
		const UStaticMesh* SM = Knight->GetSword()->GetStaticMesh();
		const FTransform W = Knight->GetSword()->GetComponentTransform();
		const FVector Tip = W.TransformPosition(FVector(0, 0, SM->GetBoundingBox().Max.Z));
		const FVector Pommel = W.TransformPosition(FVector(0, 0, SM->GetBoundingBox().Min.Z));
		if (!bIdleInit) { IdleTip0 = Tip; bIdleInit = true; }
		FHitResult H; FCollisionQueryParams Q; Q.AddIgnoredActor(Knight);
		const float Gz = GetWorld()->LineTraceSingleByChannel(H, Tip + FVector(0, 0, 80), Tip - FVector(0, 0, 200), ECC_Pawn, Q) ? H.ImpactPoint.Z : Feet();
		TipZMin = FMath::Min(TipZMin, (float)(Tip.Z - Gz)); TipZMax = FMath::Max(TipZMax, (float)(Tip.Z - Gz));
		IdleDrift = FMath::Max(IdleDrift, (float)FVector::Dist2D(Tip, IdleTip0));
		const float Hd = FVector::Dist(Pommel, Knight->GetMesh()->GetSocketLocation(TEXT("hand_r")));
		HandMin = FMath::Min(HandMin, Hd); HandMax = FMath::Max(HandMax, Hd);
		if (StepReal < 3.2) { return false; }
		Out(FString::Printf(TEXT("IDLE CHONG KIEM (1 vong 3 s): mui so voi dat %.1f..%.1f cm, so voi de giay %.1f cm, mui troi ngang %.2f cm, co tay cach duoi kiem %.1f..%.1f cm"), TipZMin, TipZMax, Tip.Z - Feet(), IdleDrift, HandMin, HandMax));
		return true;
	});
}

void ADVKTestDriver::AddAnimTests()
{
	auto Cam = [this](float Yaw) { PC->SetControlRotation(FRotator(-6.f, Knight->GetActorRotation().Yaw + Yaw, 0)); };
	Add(TEXT("anim cam"), [this, Cam]
	{
		Knight->GetArm()->TargetArmLength = 420.f; Knight->GetArm()->SocketOffset = FVector::ZeroVector; Knight->GetArm()->bEnableCameraLag = false; Knight->GetArm()->SetRelativeLocation(FVector::ZeroVector);
		if (UCameraComponent* C = Knight->FindComponentByClass<UCameraComponent>()) { C->SetFieldOfView(50.f); }
		Cam(150.f);
	}, [this] { return StepReal > 6.0; });
	Add(TEXT("anim idle"), [this] { Shot(TEXT("idle_truoc")); }, [this] { return StepReal > 0.6; });
	Add(TEXT("anim idle2"), [this, Cam] { Cam(0.f); }, [this] { return StepReal > 1.0; });
	Add(TEXT("anim idle3"), [this] { Shot(TEXT("idle_sau")); }, [this] { return StepReal > 0.6; });
	for (int32 R = 0; R < 2; ++R)
	{
		// Máy nhìn chéo; giữ W nên nhân vật đi theo hướng máy. Đổi góc nhìn chỉ để đo, ảnh chụp từ phía sau chéo.
		Add(R ? TEXT("anim run") : TEXT("anim walk"), [this, R]
		{
			PC->SetControlRotation(FRotator(-8.f, 0.f, 0)); Slip.Reset(); BallMin = 1e9f; Tries = 0; SwordRange = 0; SlipDt = 0.f;
			Key(EKeys::LeftShift, R == 1); Key(EKeys::W, true);
		}, [this, R]
		{
			static const FName Foot[2] = { TEXT("ball_l"), TEXT("ball_r") };
			const float Dt = GetWorld()->GetDeltaSeconds();
			FVector P[2]; for (int32 I = 0; I < 2; ++I) { P[I] = Knight->GetMesh()->GetSocketLocation(Foot[I]); }
			if (StepReal > 1.5 && StepReal < 7.5 && Dt > 0.f)
			{
				SlipDt = FMath::Max(SlipDt, Dt);
				// Mỗi lần mũi chân đặt xuống: độ trôi xa nhất so với chỗ đặt, cm.
				for (int32 I = 0; I < 2; ++I)
				{
					const bool bOn = P[I].Z < BallMin + 1.0f;
					if (bOn && !bPlant[I]) { Plant[I] = P[I]; PlantMax[I] = 0.f; }
					if (bOn) { PlantMax[I] = FMath::Max(PlantMax[I], (float)FVector::Dist2D(P[I], Plant[I])); }
					if (!bOn && bPlant[I]) { Slip.Add(PlantMax[I]); }
					bPlant[I] = bOn;
				}
				SwordRange = Knight->GetVelocity().Size2D();
			}
			else if (StepReal > 0.7 && StepReal <= 1.5) { BallMin = FMath::Min3(BallMin, (float)P[0].Z, (float)P[1].Z); bPlant[0] = bPlant[1] = false; }
			if (Tries < 3 && StepReal > 7.6 + 0.23 * Tries) { Shot(FString::Printf(TEXT("%s_%d"), R ? TEXT("run") : TEXT("walk"), Tries + 1)); ++Tries; }
			if (StepReal < 8.6) { return false; }
			Key(EKeys::W, false); Key(EKeys::LeftShift, false);
			Slip.Sort();
			Out(FString::Printf(TEXT("%s: %.0f cm/s, mui chan troi moi buoc trung vi %.2f p90 %.2f lon nhat %.2f cm (n=%d buoc, khung dai nhat %.0f ms)"), R ? TEXT("CHAY") : TEXT("DI"), SwordRange, Slip.Num() ? Slip[Slip.Num() / 2] : -1.f, Slip.Num() ? Slip[Slip.Num() * 9 / 10] : -1.f, Slip.Num() ? Slip.Last() : -1.f, Slip.Num(), SlipDt * 1000.f));
			return true;
		});
		AddWait(1.2f);
	}
	static const FKey Num[] = { EKeys::One, EKeys::Two, EKeys::Three, EKeys::Four, EKeys::Five, EKeys::Six, EKeys::Seven, EKeys::Eight, EKeys::Nine, EKeys::Zero };
	// Tay cầm: đẩy cần trái, giữ RT, xoay cần phải, bấm X; chụp cả bảng hướng dẫn.
	Add(TEXT("pad"), [this] { PC->SetControlRotation(FRotator(-8.f, 0.f, 0)); Slot0 = Knight->GetActorLocation(); Slot1 = FVector(Knight->SlashStarts, 0, 0); SwordRange = 0; Tries = 0; }, [this]
	{
		auto Axis = [this](const FKey& K, float V) { PC->InputKey(FInputKeyEventArgs(nullptr, FInputDeviceId::CreateFromInternalId(0), K, V, GetWorld()->GetDeltaSeconds(), 1, FPlatformTime::Cycles64())); };
		const bool bEnd = StepReal > 2.6;
		Axis(EKeys::Gamepad_LeftY, bEnd ? 0.f : 1.f);
		Axis(EKeys::Gamepad_RightX, !bEnd && StepReal > 1.0 && StepReal < 1.5 ? 1.f : 0.f);
		Key(EKeys::Gamepad_RightTrigger, StepReal > 0.8 && !bEnd);
		Key(EKeys::Gamepad_FaceButton_Left, StepReal > 1.7 && StepReal < 1.9);
		if (StepReal < 0.8) { SwordRange = Knight->GetVelocity().Size2D(); }
		if (StepReal > 1.8 && Tries == 0) { ++Tries; const FString F = OutDir / TEXT("legend.png"); FScreenshotRequest::RequestScreenshot(F, true, false); TipReach = Knight->GetVelocity().Size2D(); }
		if (StepReal < 3.2) { return false; }
		Out(FString::Printf(TEXT("TAY CAM: di %.0f, giu RT %.0f cm/s, camera xoay %.0f do, chem=%d"), SwordRange, TipReach, FRotator::NormalizeAxis(PC->GetControlRotation().Yaw), Knight->SlashStarts - (int32)Slot1.X));
		TipReach = 0.f;
		return true;
	});
	AddWait(1.0f);
	// Lượt 0: chỉ đo (chụp ảnh làm khựng khung hình); lượt 1: chỉ chụp.
	for (int32 R = 0; R < 2; ++R)
	{
	Add(R ? TEXT("plant anh") : TEXT("plant"), [this] { Tries = 0; PlantAcc = PlantBin = 0.f; PlantTrace.Reset(); }, [this, R]
	{
		Key(EKeys::Gamepad_DPad_Down, (StepReal > 0.1 && StepReal < 0.2) || (StepReal > 2.5 && StepReal < 2.6));
		if (R == 1 && Tries < 8 && StepReal > 0.35 + 0.2 * Tries) { ++Tries; Shot(FString::Printf(TEXT("chong_kiem_%d"), Tries)); }
		// Độ khựng: quãng đường của hai cổ tay, đầu và mũi kiếm trong từng 0,1 s (cm/s).
		const UStaticMesh* SM = Knight->GetSword()->GetStaticMesh();
		const FVector Now[4] = { Knight->GetMesh()->GetSocketLocation(TEXT("hand_r")), Knight->GetMesh()->GetSocketLocation(TEXT("hand_l")), Knight->GetMesh()->GetSocketLocation(TEXT("head")),
			Knight->GetSword()->GetComponentTransform().TransformPosition(FVector(0, 0, SM->GetBoundingBox().Max.Z)) };
		if (PlantAcc > 0.f) { for (int32 I = 0; I < 4; ++I) { PlantSum[I] += FVector::Dist(Now[I], PlantLast[I]); } }
		else { for (float& X : PlantSum) { X = 0.f; } PlantT0 = PlantBin = GetWorld()->GetTimeSeconds(); }
		for (int32 I = 0; I < 4; ++I) { PlantLast[I] = Now[I]; }
		PlantAcc = 1.f;
		const float Game = GetWorld()->GetTimeSeconds();
		if (Game - PlantBin >= 0.045f)
		{
			const float D = Game - PlantBin;
			if (Game - PlantT0 < 4.f) { PlantTrace += FString::Printf(TEXT(" %.2f:%.0f/%.0f/%.0f/%.0f"), Game - PlantT0, PlantSum[0] / D, PlantSum[1] / D, PlantSum[2] / D, PlantSum[3] / D); }
			for (float& X : PlantSum) { X = 0.f; } PlantBin = Game;
		}
		if (StepReal < 4.2) { return false; }
		if (R == 0) Out(TEXT("CHONG KIEM toc do cm/s (giay:tay phai/tay trai/dau/mui kiem):") + PlantTrace);
		Out(FString::Printf(TEXT("CHONG KIEM: khoa sau khi nhac=%d"), Knight->IsSlashing() ? 1 : 0));
		return true;
	});
	AddWait(0.6f);
	}
	// Chuỗi 5 đòn: bấm mỗi 0,18 s, ghi lúc vào từng đòn.
	for (int32 R = 0; R < 2; ++R)
	{
		Add(R ? TEXT("combo chay") : TEXT("combo"), [this, R]
		{
			if (R == 0) { PC->SetControlRotation(FRotator(-6.f, Knight->GetActorRotation().Yaw + 120.f, 0)); }
			Key(EKeys::W, R == 1); Key(EKeys::LeftShift, R == 1);
			Slot0 = Knight->GetActorLocation(); Tries = -1; ComboLog.Reset(); ComboT0 = -1.0;
		}, [this, R]
		{
			const float T0 = R ? 1.5f : 0.1f, End = T0 + 4.2f;
			Key(EKeys::LeftMouseButton, StepReal > T0 && StepReal < End && FMath::Fmod(StepReal, 0.18) < 0.09);
			if (StepReal > T0 + 0.3f) { Key(EKeys::W, false); Key(EKeys::LeftShift, false); }
			if (ComboT0 < 0.0 && StepReal > T0) { ComboT0 = StepReal; }
			const int32 I = Knight->GetComboIndex();
			if (I != Tries) { Tries = I; ComboLog += FString::Printf(TEXT(" %d@%.2f"), I + 1, StepReal - T0); SwordRange = StepReal; ShotN = 0; }
			if (I >= 0 && ShotN < 2 && StepReal - SwordRange > 0.2 + 0.2 * ShotN) { ++ShotN; Shot(FString::Printf(TEXT("combo%d_%d_%d"), R, I + 1, ShotN)); }
			if (StepReal < End + 2.5) { return false; }
			Out(FString::Printf(TEXT("COMBO %s:%s | di %.0f cm, khoa=%d"), R ? TEXT("dang chay") : TEXT("dung yen"), *ComboLog, FVector::Dist2D(Knight->GetActorLocation(), Slot0), Knight->IsSlashing() ? 1 : 0));
			return true;
		});
		AddWait(0.6f);
	}
	// Động tác trong game: {tên, giữ W, giữ Shift, phím}
	struct FAct { const TCHAR* Name; bool bW, bShift; FKey K; };
	static const FAct Acts[] = { { TEXT("chem_khi_di"), true, false, EKeys::LeftMouseButton }, { TEXT("chem_khi_chay"), true, true, EKeys::LeftMouseButton }, { TEXT("nhay_khi_chay"), true, true, EKeys::SpaceBar },
		{ TEXT("nhay_dung"), false, false, EKeys::SpaceBar }, { TEXT("chem_manh"), false, false, EKeys::RightMouseButton }, { TEXT("dung_buoc"), true, false, EKeys::Invalid } };
	for (const FAct& A : Acts)
	{
		Add(FString(TEXT("act ")) + A.Name, [this, A] { PC->SetControlRotation(FRotator(-8.f, 0.f, 0)); Key(EKeys::LeftShift, A.bShift); Key(EKeys::W, A.bW); },
			[this] { return StepReal > 1.5; });
		Add(FString(TEXT("act2 ")) + A.Name, [this, A]
		{
			// Đổi góc máy sẽ đổi hướng đi, nên khi giữ W chỉ xoay vai máy.
			PC->SetControlRotation(FRotator(-6.f, Knight->GetActorRotation().Yaw + (A.bW ? 0.f : 120.f), 0));
			Knight->GetArm()->SetUsingAbsoluteRotation(A.bW); Knight->GetArm()->bUsePawnControlRotation = !A.bW;
			if (A.bW) { Knight->GetArm()->SetWorldRotation(FRotator(-6.f, Knight->GetActorRotation().Yaw + 120.f, 0)); }
			Slot0 = Knight->GetActorLocation(); Tries = 0; Slot1 = FVector(Knight->SlashEnds, Knight->SlashPeaks, 0);
			if (A.K.IsValid()) { Key(A.K, true); } else { Key(EKeys::W, false); }
		}, [this, A]
		{
			if (StepReal > 0.05 && A.K.IsValid()) { Key(A.K, false); }
			const double At[6] = { 0.2, 0.47, 0.7, 0.95, 1.3, 1.7 };
			if (Tries < 6 && StepReal >= At[Tries]) { Shot(FString::Printf(TEXT("%s_%d"), A.Name, Tries + 1)); ++Tries; }
			if (StepReal < 2.7) { return false; }
			const FVector Dl = Knight->GetActorLocation() - Slot0;
			Out(FString::Printf(TEXT("%s: di %.0f cm, lech ngang %.1f, xong=%d dinh=%d, toc do cuoi %.0f, khoa=%d"), A.Name, Dl.Size2D(), Dl.Y, Knight->SlashEnds - (int32)Slot1.X, Knight->SlashPeaks - (int32)Slot1.Y, Knight->GetVelocity().Size2D(), Knight->IsSlashing() ? 1 : 0));
			Key(EKeys::W, false); Key(EKeys::LeftShift, false);
			Knight->GetArm()->SetUsingAbsoluteRotation(false); Knight->GetArm()->bUsePawnControlRotation = true;
			return true;
		});
		AddWait(1.0f);
	}
	for (int32 I = 3; I < 9; ++I)
	{
		Add(FString::Printf(TEXT("anim key %d"), I + 1), [this, I, Cam] { Cam(135.f); Tries = 0; Key(Num[I], true); Slot0.X = Knight->SlashEnds; },
		[this, I]
		{
			if (StepReal > 0.05) { Key(Num[I], false); }
			if (StepReal > 0.15 && !Knight->IsSlashing()) { Out(FString::Printf(TEXT("PHIM %d: %s sau %.2f s"), I + 1, Knight->SlashEnds > Slot0.X ? TEXT("phat xong") : TEXT("chua co clip"), StepReal)); return true; }
			const double At[4] = { 0.25, 0.47, 0.75, 1.1 };
			if (Tries < 4 && StepReal >= At[Tries]) { Shot(FString::Printf(TEXT("phim%d_%d"), I + 1, Tries + 1)); ++Tries; }
			return StepReal > 9.0;
		});
		AddWait(0.4f);
	}
}

void ADVKTestDriver::AddControlTests()
{
	for (int32 k = 0; k < 2; ++k)
	{
		Add(TEXT("W yaw"), [this, k]
		{
			SetFast(false);
			PC->SetControlRotation(FRotator(-10.f, 30.f + 90.f * k, 0));
			Slot0 = Knight->GetActorLocation();
			Key(EKeys::W, true);
		},
		[this, k]
		{
			if (StepReal < 0.7) { Slot0 = Knight->GetActorLocation(); }     // bỏ đoạn nhân vật còn đang xoay người
			if (StepReal < 1.7) { return false; }
			Key(EKeys::W, false);
			const float Yaw = (Knight->GetActorLocation() - Slot0).Rotation().Yaw;
			Out(FString::Printf(TEXT("W theo camera: yaw camera %.0f, huong di %.1f"), 30.f + 90.f * k, Yaw));
			return true;
		});
	}
	Add(TEXT("shift"), [this] { Key(EKeys::LeftShift, true); Key(EKeys::W, true); PC->SetControlRotation(FRotator(-10.f, 210.f, 0)); SwordRange = 0; },
	[this]
	{
		if (StepReal > 0.9 && StepReal < 1.0) { SwordRange = Knight->GetVelocity().Size2D(); }
		if (StepReal > 1.0) { Key(EKeys::LeftShift, false); }
		if (StepReal < 1.8) { return false; }
		Out(FString::Printf(TEXT("SHIFT: giu %.0f cm/s, nha %.0f cm/s"), SwordRange, Knight->GetVelocity().Size2D()));
		Key(EKeys::W, false);
		return true;
	});
	Add(TEXT("mouse look"), [this] { Slot0.X = PC->GetControlRotation().Yaw; },
	[this]
	{
		if (StepReal < 0.5)
		{
			PC->InputKey(FInputKeyEventArgs(nullptr, FInputDeviceId::CreateFromInternalId(0), EKeys::MouseX, 20.f, GetWorld()->GetDeltaSeconds(), 1, FPlatformTime::Cycles64()));
			return false;
		}
		if (StepReal < 0.7) { return false; }
		Out(FString::Printf(TEXT("CHUOT X: yaw %.1f -> %.1f"), Slot0.X, PC->GetControlRotation().Yaw));
		return true;
	});
}

// Camera sát gốc cây: đứng cách thân gần nhất 80 cm, quay máy một vòng 6 s, ghi độ dài cần.
void ADVKTestDriver::AddTreeTest(int32 Idx)
{
	AddTeleport(Idx);
	Add(TEXT("tim cay"), [this]
	{
		const FVector C = Knight->GetActorLocation();
		FCollisionQueryParams Q; Q.AddIgnoredActor(Knight);
		float Best = 1e9f; TreeAt = FVector::ZeroVector;
		for (int32 I = 0; I < 72; ++I)
		{
			const FVector D = FRotator(0, 5.f * I, 0).Vector(); FHitResult H;
			if (GetWorld()->LineTraceSingleByChannel(H, C + FVector(0, 0, 40), C + FVector(0, 0, 40) + D * 2500.f, ECC_Camera, Q) && FMath::Abs(H.ImpactNormal.Z) < 0.5f && H.Distance < Best) { Best = H.Distance; TreeAt = H.ImpactPoint; }
		}
		if (TreeAt.IsZero()) { Out(TEXT("CAY: khong tim thay than cay nao chan camera trong 25 m")); return; }
		const FVector Dir = (C - TreeAt).GetSafeNormal2D();
		FVector P = TreeAt + Dir * 80.f; FHitResult G;
		if (GetWorld()->LineTraceSingleByChannel(G, P + FVector(0, 0, 200), P - FVector(0, 0, 600), ECC_Pawn, Q)) { P.Z = G.ImpactPoint.Z + Knight->GetCapsuleComponent()->GetScaledCapsuleHalfHeight() + 3.f; }
		Knight->SetActorLocation(P, false, nullptr, ETeleportType::TeleportPhysics);
		PC->SetControlRotation(FRotator(-10.f, (-Dir).Rotation().Yaw, 0));
	}, [this] { return StepReal > 0.8; });
	Add(TEXT("quay quanh cay"), [this] { Slot0.X = PC->GetControlRotation().Yaw; ArmLo = 1e9f; ArmHi = ArmJump = 0.f; ArmLast = -1.f; Tries = 0; }, [this]
	{
		PC->SetControlRotation(FRotator(-10.f, Slot0.X + 60.f * FMath::Min(StepReal, 6.0), 0));
		const USpringArmComponent* A = Knight->GetArm();
		const float L = FVector::Dist(A->GetSocketLocation(USpringArmComponent::SocketName), A->GetComponentLocation());
		ArmLo = FMath::Min(ArmLo, L); ArmHi = FMath::Max(ArmHi, L);
		if (ArmLast >= 0.f) { ArmJump = FMath::Max(ArmJump, L - ArmLast); }
		ArmLast = L;
		if (Tries < 4 && StepReal > 1.5 * Tries + 0.75) { ++Tries; Shot(FString::Printf(TEXT("cay_%d"), Tries)); }
		if (StepReal < 6.6) { return false; }
		Out(FString::Printf(TEXT("CAMERA GOC CAY: can ngan nhat %.0f, dai nhat %.0f, cuoi %.0f cm; dan ra nhanh nhat %.1f cm/khung"), ArmLo, ArmHi, L, ArmJump));
		return true;
	});
}

// Đoạn diễn để quay phim (-benchmark -fps=30 -dumpmovie): đi, xoay máy, chạy, chuỗi 5 đòn từ sau và bên, chém mạnh, nhảy, chống kiếm.
void ADVKTestDriver::AddClip()
{
	const auto Look = [this](float Yaw) { PC->SetControlRotation(FRotator(-8.f, Yaw, 0)); };
	AddTeleport(13); AddWait(1.5f);
	Add(TEXT("clip di"), [this, Look] { Slot0.X = Knight->GetActorRotation().Yaw; Look(Slot0.X); Key(EKeys::W, true); }, [this, Look]
	{
		Look(Slot0.X + 90.f * FMath::SmoothStep(1.5f, 3.5f, (float)StepReal));
		Key(EKeys::LeftShift, StepReal > 4.0 && StepReal < 6.5);
		if (StepReal < 8.0) { return false; }
		Key(EKeys::W, false); return true;
	});
	AddWait(1.2f);
	for (int32 R = 0; R < 2; ++R)
	{
		Add(TEXT("clip combo"), [this, Look, R] { Look(Knight->GetActorRotation().Yaw + (R ? 90.f : 0.f)); ClickAt = 0; }, [this]
		{
			const bool bOn = StepReal > 0.8 && StepReal < 3.6;
			Key(EKeys::LeftMouseButton, bOn && FMath::Fmod(StepReal, 0.24) < 0.1);
			return StepReal > 5.4;
		});
	}
	Add(TEXT("clip manh"), [] {}, [this] { Key(EKeys::RightMouseButton, StepReal > 0.2 && StepReal < 0.3); return StepReal > 3.4; });
	Add(TEXT("clip nhay"), [] {}, [this] { Key(EKeys::SpaceBar, StepReal > 0.2 && StepReal < 0.3); return StepReal > 2.2; });
	Add(TEXT("clip chong"), [this, Look] { Look(Knight->GetActorRotation().Yaw - 130.f); }, // nhìn từ phía tay kiếm
		 [this] { Key(EKeys::F, (StepReal > 0.2 && StepReal < 0.3) || (StepReal > 3.2 && StepReal < 3.3)); return StepReal > 5.0; });
}

// Kiểm âm (chạy kèm -DVKRecord): đứng yên ở năm mốc; đòn lẻ; ngắt đòn ở nhiều thời điểm quanh mốc vút; một nhát khi đi và khi chạy.
void ADVKTestDriver::AddAudio()
{
	for (const int32 P : { 0, 5, 9, 13, 17 }) { AddTeleport(P); AddWait(5.f); }
	const auto Hit = [this](const FString& Name, const FKey& K, float Cut, float Len)
	{
		Add(TEXT("am ") + Name, [this] { S0 = Knight->SlashStarts; E0 = Knight->SlashInterrupts; M0 = Knight->SlashPeaks; bClicked = false; }, [this, Name, K, Cut, Len]
		{
			Key(K, StepReal > 0.3 && StepReal < 0.38);
			if (!bClicked && Knight->SlashStarts > S0) { bClicked = true; ClickAt = StepGame; }
			if (bClicked && Cut > 0.f && StepGame - ClickAt >= Cut && Knight->SlashInterrupts == E0 && Knight->IsSlashing()) { Knight->InterruptSlash(); }
			if (StepReal < Len) { return false; }
			Out(FString::Printf(TEXT("AM %s: don %d, dinh %d, ngat %d"), *Name, Knight->SlashStarts - S0, Knight->SlashPeaks - M0, Knight->SlashInterrupts - E0));
			return true;
		});
	};
	AddTeleport(13); AddWait(1.f);
	for (int32 I = 0; I < 3; ++I) { Hit(TEXT("don_le"), EKeys::LeftMouseButton, 0.f, 2.6f); }
	for (const float T : { 0.15f, 0.29f, 0.35f, 0.60f }) { Hit(FString::Printf(TEXT("ngat_nhe_%.2f"), T), EKeys::LeftMouseButton, T, 1.8f); }
	for (const float T : { 0.60f, 1.17f, 1.25f, 1.45f }) { Hit(FString::Printf(TEXT("ngat_manh_%.2f"), T), EKeys::RightMouseButton, T, 2.6f); }
	for (int32 R = 0; R < 2; ++R)
	{
		Add(TEXT("am len toc"), [this, R] { Key(EKeys::LeftShift, R == 1); Key(EKeys::W, true); }, [this] { return StepReal > 1.2; });
		Hit(R ? TEXT("chem_khi_chay") : TEXT("chem_khi_di"), EKeys::LeftMouseButton, 0.f, 2.2f);
		Add(TEXT("am dung"), [this] { Key(EKeys::W, false); Key(EKeys::LeftShift, false); }, [this] { return StepReal > 1.5; });
	}
	// Mặt nền: ra cỏ ngoài lối mòn ở P14; từ sân P18 đi lên bậc đá SM_Steps ở (-1900, 900).
	const auto Walk = [this](int32 From, const FVector2D& To, float Sec)
	{
		AddTeleport(From); AddWait(0.5f);
		Add(TEXT("am mat nen"), [this] { Key(EKeys::W, true); }, [this, To, Sec]
		{
			const FVector P = Knight->GetActorLocation();
			if (FVector2D::Distance(FVector2D(P), To) > 60.f) { PC->SetControlRotation(FRotator(-8.f, FMath::RadiansToDegrees(FMath::Atan2(To.Y - P.Y, To.X - P.X)), 0)); }
			if (StepReal < Sec) { return false; }
			Key(EKeys::W, false);
			Out(FString::Printf(TEXT("AM mat nen: dung o %.0f, %.0f, chan z %.0f"), P.X, P.Y, Feet()));
			return true;
		});
		AddWait(1.f);
	};
	Walk(13, FVector2D(-7800.f, 3900.f), 6.f);
	Walk(17, FVector2D(-1900.f, 900.f), 8.f);
}

void ADVKTestDriver::OnMontageStarted(UAnimMontage*) { ++MontageStarts; }

void ADVKTestDriver::BeginPlay()
{
	Super::BeginPlay();
	if (!FParse::Value(FCommandLine::Get(), TEXT("DVKOut="), OutDir)) { OutDir = FPaths::ConvertRelativePathToFull(FPaths::ProjectDir() / TEXT("../../kit/reports/MOCK/ue")); }
	IFileManager::Get().MakeDirectory(*OutDir, true);
	FString Mode = TEXT("all");
	FParse::Value(FCommandLine::Get(), TEXT("DVKMode="), Mode);
	const FVector Castle(0, 0, 1200);

	Add(TEXT("ground"), [this] { GroundCheck(); }, [] { return true; });
	AddWait(4.f);
	if (Mode == TEXT("shots"))
	{
		AddShot(TEXT("P01"), Route[1]);
		AddTeleport(5); AddShot(TEXT("P06"), Route[6]);
		AddTeleport(9); AddShot(TEXT("P10"), Castle, 1.f);
		AddTeleport(13); AddShot(TEXT("P14"), Castle, 1.f);
		AddTeleport(17); AddShot(TEXT("P18"), Castle, 2.f);
		AddShot(TEXT("P18_back"), Route[16], -2.f);
	}
	if (Mode == TEXT("route") || Mode == TEXT("all"))
	{
		AddShot(TEXT("P01"), Route[1]);
		for (int32 i = 1; i < 18; ++i)
		{
			AddGoto(i, false);
			if (i == 5) { AddShot(TEXT("P06"), Route[6]); }
			if (i == 9) { AddShot(TEXT("P10"), Castle, 1.f); }
			if (i == 13) { AddShot(TEXT("P14"), Castle, 1.f); }
			if (i == 17) { AddShot(TEXT("P18"), Castle, 2.f); AddShot(TEXT("P18_back"), Route[16], -2.f); }
		}
		for (int32 i = 16; i >= 0; --i) { AddGoto(i, true); }
	}
	if (Mode == TEXT("slash") || Mode == TEXT("all"))
	{
		Add(TEXT("shift up"), [this] { Key(EKeys::LeftShift, false); Key(EKeys::W, false); }, [] { return true; });
		AddTeleport(13);
		AddWait(0.5f);
		AddSlashTests();
		AddControlTests();
		AddTeleport(13);
		AddPortraits();
		Add(TEXT("slash frames"), [this] { Key(EKeys::LeftMouseButton, true); Tries = 0; },
		[this]
		{
			if (StepReal > 0.05) { Key(EKeys::LeftMouseButton, false); }
			const float Pk = Knight->GetSetup() && Knight->GetSetup()->SlashPeakTime > 0.f ? Knight->GetSetup()->SlashPeakTime : 0.45f * SlashLen();
			const double At[4] = { 0.55 * Pk, Pk, Pk + 0.1, Pk + 0.25 };
			if (Tries < 4 && StepReal >= At[Tries]) { Shot(FString::Printf(TEXT("slash_%d"), Tries + 1)); ++Tries; }
			return StepReal > SlashLen() + 0.5;
		});
	}
	if (Mode == TEXT("walls") || Mode == TEXT("all")) { AddWallTests(); }
	if (Mode == TEXT("char")) { AddTeleport(13); AddPortraits(); }
	if (Mode == TEXT("anim")) { AddAnimTests(); }
	if (Mode == TEXT("dash")) { AddDashTests(); }
	if (Mode == TEXT("cay")) { AddTreeTest(5); AddTreeTest(8); }
	if (Mode == TEXT("giao")) { AddSpearTests(); }
	if (Mode == TEXT("lang")) { AddLangTests(); }
	if (Mode == TEXT("doi")) { AddSwapTests(); }
	if (Mode == TEXT("clip")) { AddClip(); }
	if (Mode == TEXT("am")) { AddAudio(); }
	if (Mode == TEXT("fx"))
	{
		// Một cú chém mạnh cho mock HeavyFX: -DVKYaw= góc camera so với lưng, -DVKFrom= mốc trên đảo (bỏ trống: đứng tại chỗ).
		float Yaw = 0.f; int32 At = 0; FParse::Value(FCommandLine::Get(), TEXT("DVKYaw="), Yaw); FParse::Value(FCommandLine::Get(), TEXT("DVKFrom="), At);
		if (At > 0) { AddTeleport(FMath::Clamp(At, 1, 18) - 1); }
		Add(TEXT("fx nhin"), [this, Yaw] { PC->SetControlRotation(FRotator(-8.f, Knight->GetActorRotation().Yaw + Yaw, 0)); }, [this] { return StepReal > 2.5; });
		if (FParse::Param(FCommandLine::Get(), TEXT("DVKDiChay")))
		{
			// Kiếm lửa lúc đi, chạy, chém khi đang đi, lướt, chém dở bị lướt ngắt, bấm Caps Lock 10 lần liền (vẫn bật), rồi tắt.
			Add(TEXT("fx di chay"), [] {}, [this]
			{
				const double T = StepReal; const auto In = [T](double A, double B) { return T > A && T < B; };
				Key(EKeys::W, In(0.5, 9.0)); Key(EKeys::LeftShift, In(3.5, 6.5)); Key(EKeys::LeftMouseButton, In(2.5, 2.6) || In(5.0, 5.1) || In(7.9, 8.0)); Key(EKeys::Q, In(7.0, 7.1) || In(8.1, 8.2));
				Key(EKeys::CapsLock, In(0.1, 0.2) || (In(9.5, 11.5) && FMath::Fmod(T - 9.5, 0.2) < 0.1) || In(12.8, 12.9));
				return T > 14.0;
			});
		}
		else if (FParse::Param(FCommandLine::Get(), TEXT("DVKLight")))
		{
			// Bấm chuột trái đều tay tới khi đủ -DVKNhat= đòn (mặc định 4), rồi để đòn cuối chạy hết.
			int32 N = 4; FParse::Value(FCommandLine::Get(), TEXT("DVKNhat="), N);
			// -DVKCaps: chuỗi trơn, bấm Caps Lock, chuỗi có lửa, bấm lần nữa, chuỗi trơn. Bỏ trống: bật lửa rồi một chuỗi.
			const int32 Caps = FParse::Param(FCommandLine::Get(), TEXT("DVKCaps")) ? 3 : 1;
			for (int32 I = 0; I < Caps; ++I)
			{
				if (Caps == 1 || I > 0) { Add(TEXT("fx caps"), [] {}, [this] { Key(EKeys::CapsLock, StepReal > 0.05 && StepReal < 0.15); float Cho = 0.3f; FParse::Value(FCommandLine::Get(), TEXT("DVKCho="), Cho); return StepReal > Cho; }); }
				Add(TEXT("fx chuoi nhe"), [this] { ClickAt = Knight->SlashStarts; }, [this, N] { const int32 Done = Knight->SlashStarts - (int32)ClickAt; Key(EKeys::LeftMouseButton, StepReal > 0.2 && Done < N && FMath::Fmod(StepReal, 0.24) < 0.1); return StepReal > 0.8 + 0.55 * N + 1.7; });
			}
		}
		else
		Add(TEXT("fx chem manh"), [] {}, [this] { Key(EKeys::RightMouseButton, StepReal > 0.2 && StepReal < 0.3); return StepReal > 4.2; });
	}
	if (Mode == TEXT("doan"))
	{
		// Một đoạn tuyến: -DVKFrom=1 -DVKTo=7 [-DVKRun]; đi ngược khi From > To.
		int32 A = 1, B = 18; FParse::Value(FCommandLine::Get(), TEXT("DVKFrom="), A); FParse::Value(FCommandLine::Get(), TEXT("DVKTo="), B);
		A = FMath::Clamp(A, 1, 18) - 1; B = FMath::Clamp(B, 1, 18) - 1;
		AddTeleport(A); AddWait(1.f);
		for (int32 I = A; I != B; ) { I += B > A ? 1 : -1; AddGoto(I, FParse::Param(FCommandLine::Get(), TEXT("DVKRun"))); }
	}
	Add(TEXT("report"), [this]
	{
		FrameMs.Sort();
		if (FrameMs.Num() > 10)
		{
			double Sum = 0; for (float F : FrameMs) { Sum += F; }
			Out(FString::Printf(TEXT("Cau hinh do: %dx%d, scalability %d, r.ScreenPercentage %.0f, vsync %d"), GEngine->GameViewport->Viewport->GetSizeXY().X, GEngine->GameViewport->Viewport->GetSizeXY().Y,
				GEngine->GetGameUserSettings()->GetOverallScalabilityLevel(), IConsoleManager::Get().FindConsoleVariable(TEXT("r.ScreenPercentage"))->GetFloat(), IConsoleManager::Get().FindConsoleVariable(TEXT("r.VSync"))->GetInt()));
			FStaticResolutionFractionHeuristic Frac;
			Frac.Settings.PullRunTimeRenderingSettings(EViewStatusForScreenPercentage::Desktop);
			Frac.TotalDisplayedPixelCount = GEngine->GameViewport->Viewport->GetSizeXY().X * GEngine->GameViewport->Viewport->GetSizeXY().Y;
			const Scalability::FQualityLevels QL = Scalability::GetQualityLevels();
			Out(FString::Printf(TEXT("Ti le dung hinh thuc %.0f%% roi TSR phong len; muc chat luong (3=Epic): bong %d, GI %d, phan chieu %d, tam nhin %d, co la %d, hau ky %d, AA %d"), 100.f * Frac.ResolveResolutionFraction(),
				QL.ShadowQuality, QL.GlobalIlluminationQuality, QL.ReflectionQuality, QL.ViewDistanceQuality, QL.FoliageQuality, QL.PostProcessQuality, QL.AntiAliasingQuality));
			Out(FString::Printf(TEXT("KHUNG HINH tren duong: n=%d tb=%.1f ms p95=%.1f ms max=%.1f ms"), FrameMs.Num(), Sum / FrameMs.Num(), FrameMs[FMath::Min(FrameMs.Num() - 1, FMath::CeilToInt(0.95f * FrameMs.Num()) - 1)], FrameMs.Last()));
		}
		Out(FString::Printf(TEXT("TONG: thoi_gian_duong=%.1fs quang=%.1fm ket=%d dich_chuyen=%d roi=%d chan_thap_nhat=%.0f can_camera_ngan_nhat=%.0f khung_camera_co=%d montage=%d ket_thuc=%d"),
			RouteGameTime, RouteDist / 100, StuckCount, Teleports, FallEvents, MinFeet, MinArm, ArmShort, MontageStarts, Knight->SlashEnds));
		if (TipReach > 0.f) { Out(FString::Printf(TEXT("KIEM: tam voi mui toi da %.0f cm tu truc nhan vat (vong trong 600 cm), mui thap nhat %.0f cm so voi san"), TipReach, TipLow)); }
		SaveFiles();
	}, [this] { return StepReal > 0.5; });
	Add(TEXT("esc"), [this] { Out(TEXT("Bam ESC de thoat")); SaveFiles(); Key(EKeys::Escape, true); },
	[this]
	{
		if (StepReal < 3.0) { return false; }
		Out(TEXT("LOI: ESC khong thoat, buoc dong")); SaveFiles();
		FPlatformMisc::RequestExit(false);
		return true;
	});
}

void ADVKTestDriver::SaveFiles()
{
	const auto Enc = FFileHelper::EEncodingOptions::ForceUTF8WithoutBOM;
	FFileHelper::SaveStringArrayToFile(Lines, *(OutDir / TEXT("test_log.txt")), Enc);
	if (SlashCsv.Num() > 1) { FFileHelper::SaveStringArrayToFile(SlashCsv, *(OutDir / TEXT("slash_test.csv")), Enc); }
	if (RouteCsv.Num() > 0)
	{
		TArray<FString> R = RouteCsv;
		R.Insert(TEXT("leg,id,ue_x_cm,ue_y_cm,feet_z_cm,csv_ground_z_cm,distance_m,game_time_s"), 0);
		FFileHelper::SaveStringArrayToFile(R, *(OutDir / TEXT("route_test.csv")), Enc);
	}
}

void ADVKTestDriver::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!Knight)
	{
		PC = UGameplayStatics::GetPlayerController(this, 0);
		Knight = PC ? Cast<ADVKKnight>(PC->GetPawn()) : nullptr;
		if (!Knight) { return; }
		if (UGameViewportClient* VC = GetWorld()->GetGameViewport()) { VC->SetIgnoreInput(true); } // chuột, phím thật của người dùng không lẫn vào bài thử
		if (UAnimInstance* AI = Knight->GetMesh()->GetAnimInstance()) { AI->OnMontageStarted.AddDynamic(this, &ADVKTestDriver::OnMontageStarted); }
		LastPos = Knight->GetActorLocation();
		Out(FString::Printf(TEXT("Pawn %s mesh_that=%d kiem=%s vi_tri=%s"), *Knight->GetName(), Knight->HasRealMesh() ? 1 : 0, *GetNameSafe(Knight->GetSword()->GetStaticMesh()), *LastPos.ToString()));
	}

	const double RealDt = FApp::GetDeltaTime();
	StepReal += RealDt;
	StepGame += DeltaSeconds;

	MinFeet = FMath::Min(MinFeet, Feet());
	const bool bFall = Knight->GetCharacterMovement()->IsFalling();
	if (bFall && !bWasFalling && bOnRoute) { ++FallEvents; }
	bWasFalling = bFall;
	if (bOnRoute)
	{
		RouteGameTime += DeltaSeconds;
		RouteDist += FVector::Dist2D(Knight->GetActorLocation(), LastPos);
		LastPos = Knight->GetActorLocation();
		FrameMs.Add(RealDt * 1000.f);
		const USpringArmComponent* Arm = Knight->GetArm();
		const float L = FVector::Dist(Arm->GetSocketLocation(USpringArmComponent::SocketName), Arm->GetComponentLocation());
		MinArm = FMath::Min(MinArm, L);
		if (L < 200.f) { ++ArmShort; }
	}

	while (StepIdx < Steps.Num())
	{
		if (!bEntered)
		{
			bEntered = true; StepReal = 0; StepGame = 0;
			TFunction<void()> E = Steps[StepIdx].Enter;
			E();
		}
		TFunction<bool()> R = Steps[StepIdx].Run;
		if (!R()) { break; }
		++StepIdx; bEntered = false;
	}
}
