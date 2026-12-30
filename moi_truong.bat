@echo off
rem Nap boi moi file .bat. May khac thi tao moi_truong_rieng.bat (khong commit), vi du: set "DVK_UE=D:\UE_5.9"
for %%i in ("%~dp0.") do set "DVK=%%~fi"
if exist "%~dp0moi_truong_rieng.bat" call "%~dp0moi_truong_rieng.bat"
if not defined DVK_UE set "DVK_UE=C:\Program Files\Epic Games\UE_5.9"
if not defined DVK_BLENDER set "DVK_BLENDER=C:\Program Files\Blender Foundation\Blender 5.2\blender.exe"
