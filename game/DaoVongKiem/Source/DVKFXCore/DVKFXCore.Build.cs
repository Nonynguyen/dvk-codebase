using UnrealBuildTool;

/** Phần chung của hiệu ứng vũ khí, không thuộc nguyên tố nào. Lửa ở module DVKFire; nguyên tố mới là một module ngang hàng. */
public class DVKFXCore : ModuleRules
{
	public DVKFXCore(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
		PublicIncludePaths.Add(ModuleDirectory);
		PublicDependencyModuleNames.AddRange(new[] { "Core", "CoreUObject", "Engine" });
	}
}
