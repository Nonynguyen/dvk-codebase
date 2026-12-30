using UnrealBuildTool;

public class DaoVongKiem : ModuleRules
{
	public DaoVongKiem(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
		PublicDependencyModuleNames.AddRange(new[] {
			"Core", "CoreUObject", "Engine", "InputCore", "EnhancedInput", "AnimGraphRuntime", "Slate", "SlateCore", "PhysicsCore", "RHI", "ApplicationCore", "ProceduralMeshComponent", "DVKFXCore", "DVKFire", "DVKWeather", "RenderCore"
		});
	}
}
