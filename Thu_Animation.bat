@echo off
rem Thu animation tren map phang. Them -DVKGiao de cam giao
call "%~dp0moi_truong.bat"
if not exist "%DVK_UE%\Engine\Binaries\Win64\UnrealEditor.exe" echo KHONG THAY UNREAL 5.9 o "%DVK_UE%". Xem docs\CAI_DAT.md & pause & exit /b 1
if not exist "%~dp0game\DaoVongKiem\Binaries\Win64\UnrealEditor-DaoVongKiem.dll" call "%~dp0pipeline\ue_build.bat" || (pause & exit /b 1)
start "" "%DVK_UE%\Engine\Binaries\Win64\UnrealEditor.exe" "%~dp0game\DaoVongKiem\DaoVongKiem.uproject" /Game/DVK/V2/Maps/LV_TestAnim -game %* -windowed -ResX=1600 -ResY=900 -nosplash -log=ThuAnim.log -ExecCmds="t.MaxFPS 60"
