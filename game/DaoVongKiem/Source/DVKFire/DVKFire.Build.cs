using UnrealBuildTool;

public class DVKFire : ModuleRules
{
	public DVKFire(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
		PublicIncludePaths.Add(ModuleDirectory);
		PublicDependencyModuleNames.AddRange(new[] { "Core", "CoreUObject", "Engine", "RenderCore", "RHI", "DVKFXCore" });
		PrivateDependencyModuleNames.AddRange(new[] { "Renderer", "Projects" });
	}
}
