@echo off
call "%~dp0..\..\moi_truong.bat"
rem Goi RunUAT voi tham so nguyen van
call "%DVK_UE%\Engine\Build\BatchFiles\RunUAT.bat" %*
exit /b %errorlevel%
