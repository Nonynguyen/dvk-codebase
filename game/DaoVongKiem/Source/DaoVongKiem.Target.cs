using UnrealBuildTool;

public class DaoVongKiemTarget : TargetRules
{
	public DaoVongKiemTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Game;
		DefaultBuildSettings = BuildSettingsVersion.Latest;
		IncludeOrderVersion = EngineIncludeOrderVersion.Latest;
		ExtraModuleNames.AddRange(new[] { "DaoVongKiem", "DVKFire", "DVKWeather", "DVKFXCore" });
	}
}
