@echo off
call "%~dp0..\moi_truong.bat"
rem Bien dich module C++ cua du an (Development Editor)
call "%DVK_UE%\Engine\Build\BatchFiles\Build.bat" DaoVongKiemEditor Win64 Development -Project="%~dp0..\game\DaoVongKiem\DaoVongKiem.uproject" -WaitMutex -NoHotReloadFromIDE -MaxParallelActions=6
exit /b %errorlevel%
