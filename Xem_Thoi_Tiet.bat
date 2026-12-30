@echo off
rem Mo mockup thoi tiet va bang theo doi rieng (chi tren may nay)
call "%~dp0moi_truong.bat"
start "" pythonw "%~dp0vfx\weather\script\tien_do.py" chay 4047
timeout /t 2 >nul
start "" http://127.0.0.1:4047/
