@echo off
call "%~dp0..\..\moi_truong.bat"
rem ubt_game.bat Development|Shipping : bien dich ban game (khong dung DLL editor)
call "%DVK_UE%\Engine\Build\BatchFiles\Build.bat" DaoVongKiem Win64 %1 -Project="%~dp0..\..\game\DaoVongKiem\DaoVongKiem.uproject" -WaitMutex -NoHotReloadFromIDE -MaxParallelActions=6
exit /b %errorlevel%
