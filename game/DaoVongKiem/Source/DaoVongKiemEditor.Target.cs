using UnrealBuildTool;

public class DaoVongKiemEditorTarget : TargetRules
{
	public DaoVongKiemEditorTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Editor;
		DefaultBuildSettings = BuildSettingsVersion.Latest;
		IncludeOrderVersion = EngineIncludeOrderVersion.Latest;
		ExtraModuleNames.AddRange(new[] { "DaoVongKiem", "DVKFire", "DVKWeather", "DVKFXCore" });
	}
}
